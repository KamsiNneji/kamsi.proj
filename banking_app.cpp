#include <iostream>
using namespace std;

int main() {
	int account_balance = 100000;
	int newaccount_balance;
	int account_number = 1895187014;
	int account_numb;
	int recep_acc;
	char account_name;
	int service;
	int amount_trans;
	int bills_pay;
	int crypto_conv;
	int crypto_coin;
	int amount_chosen;
	int solana_bux;
		
	cout <<"CRYPT BANKING SERVICES  \n";
	cout <<"Select service.           \n";
	cout <<"1. Check Account Balance  \n";
	cout <<"2. Transfer               \n";
	cout <<"3. Pay Bills              \n";
	cout <<"4. Convert to Crypto      \n";
	
	cout <<"Service: ";
	cin >>  service;
	
	if (service == 1) {
		cout <<"Check Account Balance  \n";
		cout <<"To check your account balance please input your account number  \n";
		cout <<"Account Number: ";
		cin >> account_numb;
		
		if (account_numb == account_number) {
			cout <<"Dear Customer, your account balance is " << account_balance;
		} else if (account_numb != account_number) {
			cout <<"Invalid account number   \n";
		}
	}
	
	if (service == 2) {
		cout <<"Transfer   \n";
		cout <<"Account Number: ";
		cin >> account_numb;
		
		if (account_numb == account_number) {
			cout <<"Amount:  ";
			cin >> amount_trans;
			
			if (amount_trans >= account_balance) {
				cout <<"Receipient Account Number: ";
				cin >> recep_acc;
			}
			
			if (amount_trans < account_balance) {
				cout <<"Insufficient funds.";
			} else if (account_numb != account_number) {
			cout <<"Invalid account number   \n";
			}
			
		}
	}
	
	if (service == 3) {
		cout <<"Pay Bills  \n";
		cout <<"Account Number: ";
		cin >> account_numb;
		
		if (account_numb == account_number) {
			cout <<"Bill Options.   \n";
			cout <<"1. DSTV          \n";
			cout <<"2. Electricity   \n";
			cout <<"3. School Fees   \n";
			
			cout <<"Bills: ";
			cin >> bills_pay;
		} else if (account_numb != account_number) {
			cout <<"Invalid account number  \n";
		}
	}
	
	if (service == 4) {
		cout <<"Crypto to Naira  \n";
		cout <<"Account Number: ";
		cin >> account_numb;
		
		if (account_numb == account_number) {
			cout <<"Select amount to convert   \n";
			cout <<"Amount: ";
			cin >> crypto_conv;
			
			if (crypto_conv >= account_balance) {
				cout <<"Choose crypto coin   \n";
				cout <<"1. Solana    \n";
				cout <<"2. Bitcoin   \n";
				cout <<"3. Ethereum  \n";
				
				cout <<"Choose coin: ";
				cin >> crypto_coin;
				
				if (crypto_coin == 1) {
					cout <<"Convert your naira to Solana    \n";
					cout <<"Choose amount(in naira): ";
					cin >> amount_chosen;
					solana_bux = amount_chosen * 0.0000046; 
					cout <<"You have successfully converted " << amount_chosen <<"to " << solana_bux;
				}
			}
		}
	}
}