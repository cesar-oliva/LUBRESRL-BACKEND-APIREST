from django.db import models
from abstract.models.audit import Audit
from training.models.trainer import Trainer
from training.models.course import Course

# Create your models here.
class CourseTrainer(Audit):
    class Meta:
        app_label = 'training'
        verbose_name = 'course_trainer'
        verbose_name_plural = 'course_trainers'
        ordering = ['id',]

    def __str__(self):
        return '{}- {}'.format(self.performed_date,self.course)
    
    period = models.CharField(verbose_name='periodo', max_length=4,blank=True, null=False)
    course = models.ForeignKey(Course, on_delete=models.CASCADE,verbose_name='curso',null=True, blank=True)
    trainer = models.ForeignKey(Trainer, on_delete=models.CASCADE,null=True, blank=True, verbose_name='entrenador')
    performed_date = models.DateField(verbose_name='realizado',blank=False, null=False)
    start_time = models.DurationField(verbose_name="inicio")
    end_time = models.DurationField(verbose_name="cierre")