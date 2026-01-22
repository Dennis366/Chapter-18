from django.db import models

class Pizza(models.Model):
    """A pizza the restaurant offers."""
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name


class Topping(models.Model):
    """A topping for a specific pizza."""
    pizza = models.ForeignKey(Pizza, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)

    def __str__(self):
        return f"{self.name} on {self.pizza.name}"

