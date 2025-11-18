print("\nAssume that we have a triangle ABC.\n")



angle_1 = int(input("Enter the angle A of the triangle: "))

if angle_1 > 180 or angle_1 == 180:
    print("Please enter a valid angle.")
    angle_1 = int(input("Enter the angle A of the triangle: "))
 


angle_2 = int(input("Enter the angle B of the triangle: "))

if angle_2 > 180 or angle_2 == 180 or (angle_1 + angle_2) == 180 or (angle_2 + angle_1) > 180:
    print("Please enter a valid angle.")
    angle_2 = int(input("Enter the angle B of the triangle: "))
 



angle_3 = int(input("Enter the angle B of the triangle: "))

if angle_3 > 180 or angle_3 == 180:
    print("Please enter a valid angle.")
    angle_3 = int(input("Enter the angle C of the triangle: "))
 



# def angle_check_2():
#     print("\nEnter a valid angle.")
#     angle_2 = int(input("Enter the angle B of the triangle: "))
#     if angle_2 > 180 :
#         angle_check_2()

#     print(angle_1)
#     print(angle_2)
#     if angle_1 + angle_2 == 180:
#         angle_check_2()


    
# angle_check_2()




# def angle_check_3():
#     print("\nEnter a valid angle.")
#     angle_2 = int(input("Enter the angle B of the triangle: "))
#     if angle_2 > 180 :
#         angle_check_2()

#     print(angle_1)
#     print(angle_2)
#     if angle_1 + angle_2 == 180:
#         angle_check_2()


    
# angle_check_3()



#will see some other day(7/aug/2025)

