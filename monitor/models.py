from django.db import models

class WaterLevel(models.Model):
    timestamp = models.DateTimeField(auto_now_add=True)
    low = models.BooleanField(default=False)
    middle = models.BooleanField(default=False)
    high = models.BooleanField(default=False)
    pump = models.BooleanField(default=False)
    auto = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.timestamp} L:{self.low} M:{self.middle} H:{self.high} P:{self.pump} A:{self.auto}"

class Control(models.Model):
    # singleton model to store commands from web portal for NodeMCU to fetch
    timestamp = models.DateTimeField(auto_now=True)
    pump = models.BooleanField(default=False)
    auto = models.BooleanField(default=True)

    def __str__(self):
        return f"C P:{self.pump} A:{self.auto}"
