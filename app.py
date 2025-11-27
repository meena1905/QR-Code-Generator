import qrcode
upi_id=input("Enter your UPI ID: ")

#upi://pay?pa={upid_id}&pn=YourName&cu=INR
phonepe_upi=f"upi://pay?pa={upi_id}&pn=YourName&cu=INR"
googlepay_upi=f"upi://pay?pa={upi_id}&pn=YourName&cu=INR"
paytm_upi=f"upi://pay?pa={upi_id}&pn=YourName&cu=INR"

qr_phonepe=qrcode.make(phonepe_upi)
qr_googlepay=qrcode.make(googlepay_upi) 
qr_paytm=qrcode.make(paytm_upi)
qr_phonepe.save("phonepe_upi_qr.png")
qr_googlepay.save("googlepay_upi_qr.png")
qr_paytm.save("paytm_upi_qr.png")


