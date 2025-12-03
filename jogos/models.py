from django.db import models


class Categoria(models.Model):
    titulo = models.CharField(max_length=100)
    descricao = models.CharField(max_length=254)

    def __str__(self):
        return self.titulo


class Plataforma(models.Model):
    nome = models.CharField(max_length=100)
    thumb = models.CharField(max_length=1000, blank=True)

    def __str__(self):
        return self.nome


class Tags(models.Model):
    nome = models.CharField(max_length=100)
    cor = models.CharField(max_length=6)

    def __str__(self):
        return self.nome


class Jogo(models.Model):
    titulo = models.CharField(max_length=100)
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)

    data_lancamento = models.DateField()
    distribuidora = models.CharField(max_length=100)
    desenvolvedvedora = models.CharField(max_length=100)
    sinopse = models.TextField()
    descricao = models.CharField(max_length=254)

    tags = models.ManyToManyField(Tags, blank=True)
    plataformas = models.ManyToManyField(Plataforma, blank=True)

    def __str__(self):
        return self.titulo


class Resenha(models.Model):
    jogo = models.ForeignKey(Jogo, on_delete=models.CASCADE)
    titulo = models.CharField(max_length=100)
    conteudo = models.TextField()
    estrelas = models.IntegerField()
    data_publicacao = models.DateField()

    def __str__(self):
        return f"{self.titulo} - {self.jogo.titulo}"
