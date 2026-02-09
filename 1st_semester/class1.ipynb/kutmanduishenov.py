from datetime import datetime
class Masters:
    def __init__(self,name,tsena,s_time, f_time):
        self.name=name
        self.tsena=tsena
        self.s_time=s_time
        self.s_time=f_time
        self.earnings=0
        self.history=[]

    def addReservasion(self,client,time):
        self.history.append({"client":client,"time":time})
        self.earnings+=self.tsena

    def getEarnings(self):
        return self.earnings
    
    def getHistory(self):
        return self.history


class Barbershop:
    def __init__(self):
        self.masters={}
        self.reser=[]

    def addMasters(self,name,tsena,s_time, f_time):
        if name in self.masters:
            print(f'master{name} uje sushestvuet')
            return self.masters[name]==Masters(name,tsena,s_time, f_time)
        print(f'master{name} added.')

    
    def removeMaster(self,name):
        if name in self.masters:
            print(f'master{name} ne sushestvuet')
            return self.masters.pop(name)
        print(f',aster{name} removed')
        
    def reserve(self, master_name, time, client):
        if master_name not in self.masters:
            print(f"Master {master_name} ne sushestvuet.")
            return
        for res in self.reservations: 
            if res['time'] == time and res['master'] == master_name:
                print(f"place already reservation {master_name} at {time}.")
                return
        self.reservations.append({"master": master_name, "time": time, "client": client})
        self.masters[master_name].addReservation(client, time)
        print(f"Reservation boldu {client}  {master_name} at {time}.")

    def processReservations(self):
       today = datetime.now()
       for res in self.reservations:
        reservation_time = datetime.strptime(res['time'], "%d-%m-%Y %H:%M")
        if reservation_time < today and not res['processed']:
            master_name = res['master']
            self.kassa += self.masters[master_name].price
            res['processed'] = True
            print(f"Reservation on {res['time']} for master {master_name} processed. Added to kassa.")

    
    def getMasterEarnings(self, name):
        if name not in self.masters:
            print(f"Master {name} ne sushestvuet.")
            return 0
        return self.masters[name].getEarnings()

    def getMasterHistory(self, name):
        if name not in self.masters:
            print(f"Master {name} ne sushestvuet.")
            return []
        return self.masters[name].getHistory()


if __name__=="__main__":
    barber=Barbershop
    barber.addMasters('Gulnur' ,500,9:00,17:00)
    print('Added master:Gulnur')
    barber.addMasters('Sultan', 500,9:00,17:00)
    print('Get Masters:')


        