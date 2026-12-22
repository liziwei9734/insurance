from pydantic import BaseModel, ConfigDict


class BaseSchemas(BaseModel):
    # 可以让BaseModel校验字段时不仅可以基于dict获取属性，还可以基于类的字段来获取属性
    # 因此只要类A和类B的属性一样，就可以把类A的对象直接赋值给类B
    model_config = ConfigDict(from_attributes=True)
