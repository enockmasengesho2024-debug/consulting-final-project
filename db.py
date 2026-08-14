from typing import Optional

from sqlmodel import SQLModel, Session, create_engine, select

from models import( Group, Consultant, GroupDTO, ConsultantDTO, ConsultantForGroupDTO, GroupForConsultantDTO)


class ConsultingDB:
    def __init__(self):
        self.engine = create_engine("sqlite:///consulting.db")
        SQLModel.metadata.create_all(self.engine)

    def group_to_dto(self, group: Group, include_consultants: bool = False) -> GroupDTO:
        consultants = []

        if include_consultants:
            consultants = [
            ConsultantForGroupDTO(
                id=consultant.id,
                first_name=consultant.first_name,
                last_name=consultant.last_name,
                rate=consultant.rate,
                group_id=consultant.group_id,
            )
            for consultant in group.consultants
        ]
        return GroupDTO(
            id=group.id,
            name=group.name,
            consultants=consultants,
        )

    def consultant_to_dto(self, consultant: Consultant, include_group: bool = False) -> ConsultantDTO:
        group_dto = None

        if include_group and consultant.group is not None:
            group_dto = GroupForConsultantDTO(
            id=consultant.group.id,
            name=consultant.group.name,
)

        return ConsultantDTO(
            id=consultant.id,
            first_name=consultant.first_name,
            last_name=consultant.last_name,
            rate=consultant.rate,
            group_id=consultant.group_id,
            group=group_dto,
        )

    def add_group(self, group: Group) -> GroupDTO:
        with Session(self.engine) as session:
            session.add(group)
            session.commit()
            session.refresh(group)
            return self.group_to_dto(group)

    def add_consultant(self, consultant: Consultant) -> ConsultantDTO:
        with Session(self.engine) as session:
            session.add(consultant)
            session.commit()
            session.refresh(consultant)
            return self.consultant_to_dto(consultant)

    def update_group(self, group: Group) -> Optional[GroupDTO]:
        with Session(self.engine) as session:
            existing_group = session.get(Group, group.id)

            if existing_group is None:
                return None

            existing_group.name = group.name

            session.add(existing_group)
            session.commit()
            session.refresh(existing_group)

            return self.group_to_dto(existing_group)

    def update_consultant(self, consultant: Consultant) -> Optional[ConsultantDTO]:
        with Session(self.engine) as session:
            existing_consultant = session.get(Consultant, consultant.id)

            if existing_consultant is None:
                return None

            existing_consultant.first_name = consultant.first_name
            existing_consultant.last_name = consultant.last_name
            existing_consultant.rate = consultant.rate
            existing_consultant.group_id = consultant.group_id

            session.add(existing_consultant)
            session.commit()
            session.refresh(existing_consultant)

            return self.consultant_to_dto(existing_consultant)

    def delete_group(self, group_id: str) -> bool:
        with Session(self.engine) as session:
            group = session.get(Group, group_id)

            if group is None:
                return False

            session.delete(group)
            session.commit()

            return True

    def delete_consultant(self, consultant_id: str) -> bool:
        with Session(self.engine) as session:
            consultant = session.get(Consultant, consultant_id)

            if consultant is None:
                return False

            session.delete(consultant)
            session.commit()

            return True

    def select_groups(self) -> list[GroupDTO]:
        with Session(self.engine) as session:
            statement = select(Group)
            groups = session.exec(statement).all()

            return [
                self.group_to_dto(group)
                for group in groups
            ]

    def select_group(self, name: str) -> Optional[GroupDTO]:
        with Session(self.engine) as session:
            statement = select(Group).where(Group.name == name)
            group = session.exec(statement).first()

            if group is None:
                return None

            return self.group_to_dto(group, include_consultants=True)

    def select_consultants(self) -> list[ConsultantDTO]:
        with Session(self.engine) as session:
            statement = select(Consultant)
            consultants = session.exec(statement).all()

            return [
                self.consultant_to_dto(consultant, include_group=True)
                for consultant in consultants
            ]