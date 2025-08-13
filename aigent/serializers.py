# import serializers from the REST framework
from rest_framework import serializers

# import the todo data model
from .models import Aigent

# create a serializer class
class AigentSerializer(serializers.ModelSerializer):

    # create a meta class
    class Meta:
        model = Aigent
        fields = ('title','prompt')
