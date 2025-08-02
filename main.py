import tkinter as tk
from tkinter import ttk, scrolledtext
import math

class BitCounterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Decimal to Bits Counter")
        self.root.geometry("600x500")
        self.root.resizable(True, True)
        
        # Configure style
        style = ttk.Style()
        style.theme_use('clam')
        
        self.setup_ui()
    
    def setup_ui(self):
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(4, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="Decimal to Bits Counter", 
                               font=('Arial', 16, 'bold'))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # Input section
        ttk.Label(main_frame, text="Enter decimal number:", 
                 font=('Arial', 10)).grid(row=1, column=0, sticky=tk.W, pady=5)
        
        self.entry = ttk.Entry(main_frame, font=('Arial', 10), width=40)
        self.entry.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=(10, 10), pady=5)
        self.entry.bind('<Return>', lambda e: self.count_bits())
        self.entry.bind('<KeyRelease>', self.on_input_change)
        
        # Calculate button
        self.calc_button = ttk.Button(main_frame, text="Count Bits", 
                                     command=self.count_bits)
        self.calc_button.grid(row=1, column=2, padx=(5, 0), pady=5)
        
        # Clear button
        clear_button = ttk.Button(main_frame, text="Clear", 
                                 command=self.clear_all)
        clear_button.grid(row=2, column=2, padx=(5, 0), pady=5)
        
        # Results frame
        results_frame = ttk.LabelFrame(main_frame, text="Results", padding="10")
        results_frame.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), 
                          pady=(10, 0))
        results_frame.columnconfigure(0, weight=1)
        
        # Results text area
        self.results_text = scrolledtext.ScrolledText(results_frame, 
                                                     height=15, width=70,
                                                     font=('Consolas', 10),
                                                     wrap=tk.WORD)
        self.results_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        results_frame.rowconfigure(0, weight=1)
        
        # Status bar
        self.status_var = tk.StringVar()
        self.status_var.set("Ready - Enter a decimal number to count its bits")
        status_bar = ttk.Label(main_frame, textvariable=self.status_var, 
                              relief=tk.SUNKEN, anchor=tk.W)
        status_bar.grid(row=4, column=0, columnspan=3, sticky=(tk.W, tk.E), 
                       pady=(10, 0))
        
        # Initial focus
        self.entry.focus()
    
    def count_bits(self):
        try:
            input_text = self.entry.get().strip()
            if not input_text:
                self.status_var.set("Please enter a number")
                return
            
            # Convert to integer (handles very large numbers)
            number = int(input_text)
            
            # Handle special cases
            if number == 0:
                bits_needed = 1
                binary_repr = "0"
            elif number > 0:
                # For positive numbers: floor(log2(n)) + 1
                bits_needed = number.bit_length()
                binary_repr = bin(number)[2:]  # Remove '0b' prefix
            else:
                # For negative numbers, we'll show the bits needed for the absolute value
                # plus mention it's negative
                abs_number = abs(number)
                bits_needed = abs_number.bit_length()
                binary_repr = bin(abs_number)[2:]  # Remove '0b' prefix
            
            # Display results
            self.display_results(number, bits_needed, binary_repr, input_text)
            
            # Update status
            self.status_var.set(f"Calculated bits for: {input_text}")
            
        except ValueError:
            self.status_var.set("Error: Please enter a valid integer")
            self.results_text.delete(1.0, tk.END)
            self.results_text.insert(tk.END, "ERROR: Invalid input. Please enter a valid integer.\n")
        except Exception as e:
            self.status_var.set(f"Error: {str(e)}")
            self.results_text.delete(1.0, tk.END)
            self.results_text.insert(tk.END, f"ERROR: {str(e)}\n")
    
    def display_results(self, number, bits_needed, binary_repr, original_input):
        self.results_text.delete(1.0, tk.END)
        
        # Header
        self.results_text.insert(tk.END, "=" * 60 + "\n")
        self.results_text.insert(tk.END, "BIT COUNTING RESULTS\n")
        self.results_text.insert(tk.END, "=" * 60 + "\n\n")
        
        # Input information
        self.results_text.insert(tk.END, f"Original Input: {original_input}\n")
        self.results_text.insert(tk.END, f"Decimal Number: {number:,}\n")
        
        if number < 0:
            self.results_text.insert(tk.END, f"Absolute Value: {abs(number):,}\n")
        
        self.results_text.insert(tk.END, f"\nBits Required: {bits_needed} bits\n\n")
        
        # Binary representation (with formatting for readability)
        self.results_text.insert(tk.END, "Binary Representation:\n")
        
        if len(binary_repr) <= 64:
            # For smaller numbers, show the full binary
            formatted_binary = self.format_binary(binary_repr)
            self.results_text.insert(tk.END, f"{formatted_binary}\n")
        else:
            # For very large numbers, show first and last parts
            self.results_text.insert(tk.END, f"(First 32 bits): {binary_repr[:32]}\n")
            self.results_text.insert(tk.END, f"(Last 32 bits):  {binary_repr[-32:]}\n")
            self.results_text.insert(tk.END, f"Total length: {len(binary_repr)} bits\n")
        
        # Additional information
        self.results_text.insert(tk.END, f"\nAdditional Information:\n")
        self.results_text.insert(tk.END, f"- Number of digits (decimal): {len(str(abs(number)))}\n")
        self.results_text.insert(tk.END, f"- Number of bits (binary): {bits_needed}\n")
        
        if number > 0:
            self.results_text.insert(tk.END, f"- Range: 2^{bits_needed-1} to 2^{bits_needed}-1\n")
            self.results_text.insert(tk.END, f"- Hexadecimal: 0x{number:X}\n")
        elif number < 0:
            self.results_text.insert(tk.END, f"- This is a negative number\n")
            self.results_text.insert(tk.END, f"- Absolute value hex: 0x{abs(number):X}\n")
        
        # Memory usage estimation
        bytes_needed = math.ceil(bits_needed / 8)
        self.results_text.insert(tk.END, f"- Minimum bytes needed: {bytes_needed}\n")
        
        if bytes_needed >= 1024:
            kb = bytes_needed / 1024
            if kb >= 1024:
                mb = kb / 1024
                self.results_text.insert(tk.END, f"- Memory: ~{mb:.2f} MB\n")
            else:
                self.results_text.insert(tk.END, f"- Memory: ~{kb:.2f} KB\n")
        
        self.results_text.insert(tk.END, "\n" + "=" * 60 + "\n")
    
    def format_binary(self, binary_str):
        # Add spaces every 4 bits for readability
        formatted = ""
        for i, bit in enumerate(binary_str):
            if i > 0 and i % 4 == 0:
                formatted += " "
            formatted += bit
        return formatted
    
    def on_input_change(self, event):
        # Update status as user types
        input_text = self.entry.get().strip()
        if input_text:
            self.status_var.set(f"Ready to calculate bits for: {input_text}")
        else:
            self.status_var.set("Ready - Enter a decimal number to count its bits")
    
    def clear_all(self):
        self.entry.delete(0, tk.END)
        self.results_text.delete(1.0, tk.END)
        self.status_var.set("Ready - Enter a decimal number to count its bits")
        self.entry.focus()

def main():
    root = tk.Tk()
    app = BitCounterApp(root)
    
    # Add some example text on startup
    app.results_text.insert(tk.END, "Welcome to the Decimal to Bits Counter!\n\n")
    app.results_text.insert(tk.END, "This tool can handle numbers of unlimited size.\n\n")
    app.results_text.insert(tk.END, "Examples to try:\n")
    app.results_text.insert(tk.END, "- Small numbers: 7, 255, 1024\n")
    app.results_text.insert(tk.END, "- Large numbers: 123456789012345678901234567890\n")
    app.results_text.insert(tk.END, "- Powers of 2: 1024, 65536, 1048576\n")
    app.results_text.insert(tk.END, "- Negative numbers are supported too!\n\n")
    app.results_text.insert(tk.END, "Enter a number above and press Enter or click 'Count Bits'.\n")
    
    root.mainloop()

if __name__ == "__main__":
    main()