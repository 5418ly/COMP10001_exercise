if( float(input("How much does it cost? "))/0.05%1 >0.5):
        print("The price was rounded up! Pay card.")
else:
        print("The price didn't change or was rounded down! Pay cash!")