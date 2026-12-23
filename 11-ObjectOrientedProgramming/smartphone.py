from contact import Contact
from contact_list import Contact_List


def main():
    moj_telefon = Contact_List()
    moj_telefon.wprowadz(Contact("John Brown", "brown@onet.pl", "555234000"))
    moj_telefon.wprowadz(Contact("Anna May", "am@o2.pl", "232000199"))
    moj_telefon.wprowadz(Contact("George Small", "smallg@google.pl", "222999100"))
    moj_telefon.wprowadz(Contact("Paola Big", "bigpaola@poczta.pl", "100200300"))
    moj_telefon.pokaz()


if __name__ == "__main__":
    main()