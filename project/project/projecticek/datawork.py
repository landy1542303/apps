from .models import Klient, LTR
def GetKlients():
    klients = Klient.objects.all()
    print(klients)