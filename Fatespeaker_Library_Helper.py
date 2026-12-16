#================================ Fatespeaker's Library Book Checklist ===================================
print("================================ Fatespeaker's Library Book Checklist ===================================")
print("Oh! I did'nt see u there hmmmm i suspect that there are BOOKS in your future! Oh well Starflight told me to re- organize the books since  the vlcano left him blind Poor Starflight! Anyways how areb yuuuuu.... a=sfasbcs(Fatespeaker talks) - Fatespeaker")

scrolls = ["The Scorching", "A animus histories", "A nightwing guide to Pyrrhia", "A guide to the dragon World by Starflight", "Jade Mountain Acdemy Curiculum"]
copies = [4, 6, 0, 3, 2]

Fatespeaker = {book: hiii for book, hiii in zip(scrolls, copies)}
print("Full Library Stock:", Fatespeaker)

At_JMA = [book for book in scrolls if Fatespeaker[book] > 0]
print("Books Available:", At_JMA)

chosen_book = input("Which scroll do you want to borrow? ")

if chosen_book not in Fatespeaker or Fatespeaker[chosen_book] == 0:
    print(chosen_book, "is not available! Oops. Will ask Starflight to get a new copy WHY does everyone burn the scrolls AND homework? Also i cant find this one so cant stamp it  - FATESPEAKER")
    exit()


burning_fees = [5, 8, 4, 6, 7]
AACK_youBurntyourhomeworktoo= int(input("Enter the extra library fee for burning homework THATS NOT 0 to add to every book: "))
Final_fees = list(map(lambda fee: fee + AACK_youBurntyourhomeworktoo, burning_fees))
print("Updated Late Fees:", Final_fees)

book_index = scrolls.index(chosen_book)
chosen_fee = Final_fees[book_index]
print("Burning fee for", chosen_book, "after update:", chosen_fee, "Extra lessons on History & Hunting with Tsunami , Webs and Clay")

Fatespeaker[chosen_book] = Fatespeaker[chosen_book] - 1
print(chosen_book, "borrowed! Remaining scrolls:", Fatespeaker[chosen_book])

print("")
print("===== LIBRARY SCROLL CHECKER =====")
print("Scroll Borrowed:", chosen_book)
print("Burning Fee:", chosen_fee)
print("Updated Library Scrolls:", Fatespeaker)
print("=============================================")