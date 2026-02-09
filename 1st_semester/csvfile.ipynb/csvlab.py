# from csv import reader

# def get_students_average(filename):
#     with open('exam_final.csv', 'r') as fid:
#         next(fid)  
#         data = list(reader(fid))

#         student_scores = {}
        
#         for row in data:
#             name = row[1]
#             quizzes = row[2:12]  

    
#             student_scores[name] = student_scores.get(name, {'quiz': []})

          
#             for quiz in quizzes:
#                 if quiz: 
#                     try:
#                         quiz_score = float(quiz)  
#                         student_scores[name]['quiz'].append(quiz_score)
#                     except ValueError:
#                         continue  
#             student_scores[name]['quiz'] = sorted(student_scores[name]['quiz'], reverse=True)[:7]

     
#         for student, scores in student_scores.items():
#             quiz_average = sum(scores['quiz']) / len(scores['quiz']) if scores['quiz'] else 0
#             yield f'{student}: {quiz_average}'

# for result in get_students_average('exam_final.csv'):
#     print(result)


# my_name = 'Kutman Duishenov'
# from csv import reader
# def get_average_score(filename):
#     with open(filename) as fid:
#         r = reader(fid)
#         '''YOUR CODE HERE'''
#         ###return [(None, None)]

# from csv import reader, writer
# scores = get_average_score("exam4.csv")
# d = {name:score for name, score in scores}
# out = []
# with open('result.csv') as fid:
#     r = reader(fid)
#     out.append(list(next(r)) + [my_name])
#     for i in r:
#         res = i + [d.get(i[0],'')]
#         out.append(res)
# with open('result.csv', 'w', newline='') as fid:
#     w = writer(fid)
#     w.writerows(out)


# from csv import reader
# from collections import defaultdict
# result=[]
# with open('exam_final.csv') as fid:
#    r=list(reader(fid))
#    data=r[0]
#    r=r[::-1]

# def get_avr_grade ():
#     name_id=data.index('names')
#     mid_id=data.index('10/2/2024')
#     id=data.index('id')
#     take=[name_id,mid_id,id]
#     for line in r:
#         try:
#             midterm=int(line[mid_id])
#         except:
#             midterm=0
#         name=line[name_id]
#         quizes=[]
#         for i in line:
#             if i not in take:
#                     quizes.append(i)
#         quiz=[]
#         for j in quizes:
#             try:
#                 quiz.append(int(j))
#             except:
#                 quiz.append(0)

#         quiz=sorted(quiz,reverse=True)[:7]
#         print(quiz)
#         avg=sum(quiz)/len(quiz)
#         all_avg=(avg*0.7+midterm*0.075)/0.775
#         result.append((name,all_avg))
#     return result
# print(get_avr_grade()) 


# from csv import reader
# with open('exam_final.csv')as fid:
#     r=list(reader(fid))
#     lines = fid.readlines()[1:]

# students=[]
# for line in lines:
#     name,midterm_date,quiz_date=line.strip().strip(",")
#     students.append{
#         'name':name,
#         'midterm_date':midterm_date,
#         'quiz_date':quiz_date
#     }
# for student in students:
#     print(f'{student['name']} quiz kachan bolot')
#     print(f'{student[quiz_date]}\n')
    


from csv import reader
from collections import defaultdict
from time import datetime
with open('parking_data.csv',encoding='UTF8') as fid:
     parking=list(reader(fid))[1:]

with open('cars.csv',encoding='UTF8') as fid:
    next(fid)
    file=reader(fid)
    cars={str(i[0]):i[1] for i in file}
with open('owners.csv',encoding='UTF8') as fid:
        next(fid)
        file=reader(fid)
        owners={i[0]:i[1] for i in file}
with open('shopping_centers.csv',encoding='UTF8') as fid:
        next(fid)
        file=reader(fid)
        tc={i[1]:i[0] for i in file}

# 1. Рассчитайте общее количество каждого автомобиля на парковке.Используя данные из файлов parking_data.csv и cars.csv, напишите программу, которая рассчитывает общее количество каждого автомобиля, припаркованного на различных парковках. Выведите список автомобилей с количеством парковок для каждого.
def allcount():
        total=defaultdict(int)
        for line in parking:
           name=cars.get(line[1])
           total[name]+=1
        return total
# print(allcount())
# 2. Объедините данные о парковках и владельцах автомобилей для анализа.Объедините данные из файлов parking_data.csv и owners.csv, чтобы составить отчет, показывающий, сколько раз каждый владелец припарковал свою машину в ТЦ. Выведите имя владельца и количество парковок для каждого.
def skolkoraz():
        total=defaultdict(int)
        for line in parking:
            name=owners.get(line[1])
            total[name]+=1
        return total
# print(skolkoraz())
# 3. Найдите владельца, который чаще всего паркуется в одном и том же месте.Используя данные из файлов parking_data.csv и owners.csv, найдите владельца, который чаще всего припарковывает свою машину на одном и том же парковочном месте.
def oftenpark():
        total=defaultdict(dict)
        for line in parking:
            name=owners.get(line[1],"unknow")
            total[name][line[0]]=total[name].get(str(line[0]),0)+1
        return total
# print(oftenpark())
# 4. Найдите количество машин, припаркованных в каждом ТЦ.Используя данные из файлов parking_data.csv и shopping_centers.csv, найдите количество машин, припаркованных в каждом ТЦ. Выведите количество парковок для каждого ТЦ.
def kolcar():
      kol=defaultdict(int) 
      for line in parking:
            name=tc.get(line[4])
            kol[name]+=1
      return kol
print(kolcar())
# 5. Определите, в каком ТЦ было больше всего парковок для автомобилей с определённым типом.Используя данные из файлов parking_data.csv, cars.csv и shopping_centers.csv, определите, в каком ТЦ было больше всего парковок для автомобилей с определённым типом (например, легковые автомобили или внедорожники).
def mxpark():
    tc=defaultdict(dict)
    for line in parking:
        nametc=tc.get(line[4])
        name=cars.get(line[1],'unknow')

        tc[nametc][name]=tc[nametc].get(name,0)+1
    return tc
print(mxpark)
# 6. Рассчитайте среднее время парковки для каждой машины.Используя данные из файлов parking_data.csv и cars.csv, рассчитайте среднее время парковки для каждой машины. Для этого нужно вычислить разницу между временем въезда и выезда для каждой записи в parking_data.csv и вычислить среднее время для каждой машины.
# def avgTime():
#       total=defaultdict(list)
#       for line in parking:
#             name=cars.get(line[1],'unknow')
#             sttime=line[2]
#             endtime=line[3]
#             data_format='%Y-%m-%d %H:%'
# 7. Определите, какой ТЦ имеет наибольшее количество уникальных парковочных мест.Используя данные из файлов parking_data.csv и shopping_centers.csv, определите, в каком ТЦ имеется наибольшее количество уникальных парковочных мест (не повторяющихся мест).
def unique():
      torg=defaultdict(dict)
      for line in parking:
        namet=tc.get(line[4])
        if line[0] not in  torg[namet]:
              torg[namet].append(line[0])
      for k,v in torg.items():
            torg[k]=len(v)
      return torg
print(unique())
                  
# 5. Определите, в каком ТЦ было больше всего парковок для автомобилей с определённым типом.Используя данные из файлов parking_data.csv, cars.csv и shopping_centers.csv, определите, в каком ТЦ было больше всего парковок для автомобилей с определённым типом (например, легковые автомобили или внедорожники).
def maxpark():
      tcc=defaultdict(dict)
      for line in parking:
            namet=tc.get(line[4])
            name=cars.get(line[1],'unknow')

            tcc[namet][name]=tcc[namet].get(name,0)+1
      return tcc
# print(maxpark())
# 6. Рассчитайте среднее время парковки для каждой машины.Используя данные из файлов parking_data.csv и cars.csv, рассчитайте среднее время парковки для каждой машины. Для этого нужно вычислить разницу между временем въезда и выезда для каждой записи в parking_data.csv и вычислить среднее время для каждой машины.
def avgtime():
      total=defaultdict(list)
      for line in parking:
            name=cars.get(line[1],'unknow')
            sttime=line[2]
            endtime=line[3]
            date_format = '%Y-%m-%d %H:%M'
            date1 = (datetime.strptime(sttime, date_format))
            date2 = (datetime.strptime(endtime, date_format))
            total[name].append((date2-date1).total_seconds())
      for k,v in total.items():
            total[k]=sum(v)/len(v)
      return total
# print(avgtime())
# 7. Определите, какой ТЦ имеет наибольшее количество уникальных парковочных мест.Используя данные из файлов parking_data.csv и shopping_centers.csv, определите, в каком ТЦ имеется наибольшее количество уникальных парковочных мест (не повторяющихся мест).
def unique():
      torg=defaultdict(list)
      for line in parking:
          namet=tc.get(line[4])
          if line[0] not in torg[namet]:
                torg[namet].append(line[0])
      for k,v in torg.items():
            torg[k]=len(v)
      return torg
# print(unique())
# 8. Рассчитайте общее время, которое машины потратили на парковке в каждом ТЦ.Используя данные из файлов parking_data.csv и shopping_centers.csv, рассчитайте общее время, которое все машины потратили на парковке в каждом ТЦ. Выведите результаты по каждому ТЦ.
def alltime():
      total=defaultdict(list)
      for line in parking:
            name=cars.get(line[1],'unknow')
            sttime=line[2]
            endtime=line[3]
            date_format = '%Y-%m-%d %H:%M'
            date1 = (datetime.strptime(sttime, date_format))
            date2 = (datetime.strptime(endtime, date_format))
            total[name].append((date2-date1).total_seconds())
      for k,v in total.items():
            total[k]=sum(v)
      return total
# print(alltime())
# 9. Найдите владельца, который припарковал свою машину в ТЦ больше всего раз.Используя данные из файлов parking_data.csv и owners.csv, определите владельца, который припарковал свою машину в ТЦ больше всего раз. Выведите имя владельца и количество парковок.
def thebest():
      total=defaultdict(dict)
      for line in parking:
            name=owners.get(line[1],'unknow')
            namet=tc.get(line[4])
            total[namet][name]=total[namet].get(name,0)+1
      return total
# print(thebest())
# 10. Определите, какой тип автомобиля чаще всего парковался в каждом ТЦ.Используя данные из файлов parking_data.csv и cars.csv, определите, какой тип автомобиля (например, легковой, внедорожник, минивэн) чаще всего парковался в каждом ТЦ. Выведите результаты для каждого ТЦ.
def tipavto():
      total=defaultdict(dict)
      for line in parking:
        name=cars.get(line[1],'unknow')
        namet=tc.get(line[4])  
        total[namet][name]=total[namet].get(name,0)+1
      return total
# print(tipavto())
# 11. Найдите автомобиль, который припарковался в наибольшем количестве различных парковочных мест.Используя данные из файлов parking_data.csv и cars.csv, найдите автомобиль, который припарковался в наибольшем количестве различных парковочных мест. Выведите номер машины и количество мест.
def difparking():
      total=defaultdict(list)
      for line in parking:
            car=cars.get(line[1],'unknown')
            if line[0] not in total[car]:
                  total[car].append(line[0])
      return total
# print(difparking())
# 12. Найдите количество парковок для каждого типа автомобиля.Используя данные из файлов parking_data.csv и cars.csv, посчитайте, сколько раз каждый тип автомобиля (легковой, внедорожник, и т.д.) припарковался на различных парковках. Выведите результаты.
# 12==11
# 13. Определите, какой ТЦ имеет наибольшее количество автомобилей одного типа.Используя данные из файлов parking_data.csv, cars.csv и shopping_centers.csv, определите, в каком ТЦ больше всего припарковано автомобилей одного типа (например, внедорожников).
def once():
      total=defaultdict(dict)
      for line in parking:
        car=cars.get(line[1],'unknow')
        name=tc.get(line[4])
        total[name][car]=total[name].get(car,0)+1
      return total
# print(once())
# 14. Рассчитайте общее время парковки для каждого автомобиля.Используя данные из файлов parking_data.csv и cars.csv, рассчитайте общее время, которое каждый автомобиль провел на парковке. Выведите результаты для каждого автомобиля.
def all():
      total=defaultdict(list)
      for line in parking:
            name=line[0]
            sttime=line[2]
            endtime=line[3]
            date_format = '%Y-%m-%d %H:%M'
            date1 = (datetime.strptime(sttime, date_format))
            date2 = (datetime.strptime(endtime, date_format))
            total[name].append((date2-date1).total_seconds())
      for k,v in total.items():
            total[k]=sum(v)
      return total
# print(all())
# 15. Определите владельца, который припарковался в ТЦ в самое позднее время.Используя данные из файлов parking_data.csv и owners.csv, определите владельца, который припарковался в ТЦ в самое позднее время. Выведите имя владельца и время парковки.
def night():
      num=''
      times=''
      for line in parking:
            time=line[2][11:]
            if time>times:
                  times=time
                  num=line[1]
      return num,times
print(night())