from django.contrib import admin
from .models import Categoria, Plataforma, Tags, Jogo, Resenha

# Register your models here.




@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ("id", "titulo", "descricao")
    search_fields = ("titulo",)



@admin.register(Plataforma)
class PlataformaAdmin(admin.ModelAdmin):
    list_display = ("id", "nome", "thumb")
    search_fields = ("nome",)




@admin.register(Tags)
class TagsAdmin(admin.ModelAdmin):
    list_display = ("id", "nome", "cor")
    search_fields = ("nome",)




@admin.register(Jogo)
class JogoAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "titulo",
        "categoria",
        "data_lancamento",
        "distribuidora",
        "desenvolvedvedora",
    )

    search_fields = ("titulo", "distribuidora", "desenvolvedvedora")
    list_filter = ("categoria", "data_lancamento", "tags", "plataformas")

    filter_horizontal = ("tags", "plataformas")



@admin.register(Resenha)
class ResenhaAdmin(admin.ModelAdmin):
    list_display = ("id", "titulo", "jogo", "estrelas", "data_publicacao")
    list_filter = ("estrelas", "data_publicacao", "jogo")
    search_fields = ("titulo", "conteudo")