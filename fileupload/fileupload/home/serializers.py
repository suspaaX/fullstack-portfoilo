from rest_framework import serializers
from .models import*

    class Meta:
        model = Files
        fields = '__all__'


class Filelistserializers(serializers.serializer):
    File = serializers.ListField(
        child = serializers.FileField(max_length = 100000 , allow_empty_file = False , use_url = False)
    )

    def zip_files(self,folder):
        shutil.make_archieve(f'public/static/zip/{folder}','zip',f'public/static/{folder}')

    def create(self, validate_data):
        folder = folder.objects.create()
        file = validate_data.pop('files')
        files_obj = []
        for files in files:
            files_obj = files.object.create(folder = folder, file =file)
            files.objs.append(files_obj)

           self.zip_files(folder.uid) 

        return {'files' :{}, 'folder':str(folder.uid)}