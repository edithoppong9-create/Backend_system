from sqlalchemy import Column, String, ForeignKey
from sqlalchemy.orm import relationship
from models.base_model import Base
from utils.uuid_generator import generate_uuid


#creating models - Laptops
class Laptops(Base):
    """designing a laptop"""

    __tablename__ = "Laptop"

    id = Column(String(60),primary_key=True, default=generate_uuid)
    name = Column(String(50), nullable=False)
    model = Column(String(50), nullable=False)
    Students_id = Column(String(60), ForeignKey('students.id'), nullable=False)

    Students = relationship("Students", back_populates="Laptops")

    def __str__(self):
        return(
             f"Id:{self.id}, Laptop_name:{self.Laptop_name}, Model:{self.model}, Owner:{self.Students_id}"
            )