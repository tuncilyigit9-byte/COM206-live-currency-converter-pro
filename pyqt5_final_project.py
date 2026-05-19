import sys
import os
import requests
from PySide6.QtWidgets import QApplication, QMainWindow, QMessageBox
from PySide6.QtUiTools import QUiLoader

class CurrencyConverterApp(QMainWindow):
    def __init__(self):
        super().__init__()
        
        # ==============================================================================
        # AUTOMATIC FILE PATH RESOLVER (PREVENTS FOLDER MISMATCH ERRORS)
        # ==============================================================================
        # Get the absolute directory path of the current script file
        current_dir = os.path.dirname(os.path.abspath(__file__))
        # Combine the directory path with the UI filename to get the exact path
        ui_path = os.path.join(current_dir, "currency_converter.ui")
        
        # Dynamically load the user interface (.ui) file designed in Qt Designer
        self.ui = QUiLoader().load(ui_path, self)
        
        # Set a professional window title for the presentation
        self.ui.setWindowTitle("Live Currency Converter PRO")
        
        # Connect the 'Convert' button's click event to the main logic function
        self.ui.btn_convert.clicked.connect(self.convert_currency)

    def convert_currency(self):
        # Retrieve the text input from the amount field and strip any leading/trailing whitespaces
        input_amount = self.ui.txt_amount.text().strip()
        
        # Error Handling 1: Validate if the amount input field is empty
        if not input_amount:
            QMessageBox.warning(self, "Input Error", "Please enter an amount to convert!")
            return
            
        # Error Handling 2: Prevent app crash if the user enters non-numeric characters (letters/symbols)
        try:
            amount = float(input_amount)
        except ValueError:
            QMessageBox.critical(self, "Data Error", "Please enter a valid numeric value!")
            return
            
        # Get the currently selected currencies from both combo boxes
        from_currency = self.ui.cmb_from.currentText()
        to_currency = self.ui.cmb_to.currentText()
        
        # Optimization: If source and target currencies are identical, bypass the API request
        if from_currency == to_currency:
            self.ui.lbl_result.setText(f"Result: {amount:.2f} {to_currency}")
            return

        # ==============================================================================
        # REAL-TIME API INTEGRATION (ExchangeRate-API)
        # ==============================================================================
        API_KEY = "204a3614e8bb8e95b2658a9f"
        url = f"https://v6.exchangerate-api.com/v6/{API_KEY}/latest/{from_currency}"
        
        try:
            # Send an HTTP GET request to the exchange rate API endpoint
            response = requests.get(url)
            data = response.json()
            
            # Verify if the API server processed the request successfully
            if data.get("result") == "success":
                # Extract the specific exchange rate for the target currency from the response dictionary
                exchange_rate = data["conversion_rates"][to_currency]
                
                # Perform the currency conversion calculation
                total = amount * exchange_rate
                
                # Update the result label on the UI, formatted to 2 decimal places (.2f)
                self.ui.lbl_result.setText(f"Result: {total:.2f} {to_currency}")
            else:
                # Handle API authentication failures or rate limit exceeded issues
                self.ui.lbl_result.setText("API Error: Invalid Key or Request!")
                
        except requests.exceptions.ConnectionError:
            # Prevent the application from freezing or crashing if there is no internet connection
            QMessageBox.critical(self, "Network Error", "Please check your internet connection and try again!")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = CurrencyConverterApp()
    window.ui.show()
    sys.exit(app.exec())