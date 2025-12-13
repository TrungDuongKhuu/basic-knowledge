import java.util.*;
import java.io.*;

public class TransactionProcessing {
    private ArrayList<Payment> paymentObjects;
    private IDCardManagement idcm;
    
    public TransactionProcessing(String idCardPath, String paymentPath) {
        idcm = new IDCardManagement(idCardPath);
        readPaymentObject(paymentPath);
    
    }

    public ArrayList<Payment> getPaymentObject() {
        return this.paymentObjects;
    }

    // Requirement 3
    public boolean readPaymentObject(String path) {
        //code here
        paymentObjects = new ArrayList<Payment>();
        try {
            File file = new File(path);
            Scanner sc = new Scanner(file);
            while (sc.hasNextLine()== true){
                String tempString = sc.nextLine();
                for (int i = 0; i < idcm.getIDCards().size(); i++){

                    String a = idcm.getIDCards().get(i).toString();
                    String[] b = a.split(",");
                    String[] c = tempString.split(","); // for BankAcc
                    
                    if (tempString.length()==6 && a.contains(tempString)){
                        IDCard temp = new IDCard(Integer.parseInt(b[0].trim()), b[1], b[2], b[3], b[4], 
                        Integer.parseInt(b[5].trim()));
                        paymentObjects.add(new ConvenientCard(temp));
                    }else if (tempString.length()==7 && a.contains(tempString)){
                        paymentObjects.add(new EWallet(Integer.parseInt(tempString.trim())));
                    }else if (tempString.length()==11 && b[0].equals(c[0])){
                        if(c.length >= 2){
                            paymentObjects.add(new BankAccount(Integer.parseInt(c[0].trim()),
                            Double.parseDouble(c[1].trim())));
                        }
                    }
                }
            }
            sc.close(); 
        }catch (FileNotFoundException e){
            e.printStackTrace();
            return false;
        }catch (CannotCreateCard f){
            f.printStackTrace();
            return false;
        }
        return true;
    }


    // Requirement 4
    public ArrayList<ConvenientCard> getAdultConvenientCards() {
        //code here
        ArrayList <ConvenientCard> getAdult = new ArrayList<ConvenientCard>();
        for(int i = 0; i < paymentObjects.size(); i++){
            if(paymentObjects.get(i) instanceof ConvenientCard){
                ConvenientCard a = (ConvenientCard) paymentObjects.get(i);
                if(a.getType().equals("Adult")){
                    getAdult.add(a);
                }
            }
        }
        return getAdult;
    }

    // Requirement 5
    public ArrayList<IDCard> getCustomersHaveBoth() {
        //code here
        ArrayList<IDCard> getCustomerHave = new ArrayList<IDCard>();
        ArrayList<ConvenientCard> getConvenientCards = new ArrayList<ConvenientCard>();
        ArrayList<EWallet> getEWallets = new ArrayList<EWallet>();
        ArrayList<BankAccount> getBankAccounts = new ArrayList<BankAccount>();
        ArrayList<IDCard> temp = new ArrayList<IDCard>();
        for(int i = 0; i < paymentObjects.size(); i++){
            if(paymentObjects.get(i) instanceof ConvenientCard){
                ConvenientCard a = (ConvenientCard) paymentObjects.get(i);
                getConvenientCards.add(a);
            }
            if(paymentObjects.get(i) instanceof EWallet){
                EWallet b = (EWallet) paymentObjects.get(i);
                getEWallets.add(b);
            }
            if(paymentObjects.get(i) instanceof BankAccount){
                BankAccount c = (BankAccount) paymentObjects.get(i);
                getBankAccounts.add(c);
            }
        }
        if(getConvenientCards.size() > getEWallets.size()){
            for(int i = 0; i < getConvenientCards.size(); i++){
                for (int j = 0; j < getEWallets.size(); j++){
                    if(getConvenientCards.get(i).getIdCard().getSDT()==getEWallets.get(j).getSDT()){
                        IDCard tempIdCard = (IDCard) getConvenientCards.get(i).getIdCard();
                        temp.add(tempIdCard);
                    }
                }
            }
        }else {
            for(int i = 0; i < getEWallets.size(); i++){
                for (int j = 0; j < getConvenientCards.size(); j++){
                    if(getConvenientCards.get(j).getIdCard().getSDT()==getEWallets.get(i).getSDT()){
                        IDCard tempIdCard = (IDCard) getConvenientCards.get(j).getIdCard();
                        temp.add(tempIdCard);
                    }
                }
            }
        }
        if (temp.size() > getBankAccounts.size()) {
            for (int i = 0; i < temp.size(); i++) {
                for (int j = 0; j < getBankAccounts.size(); j++) {
                    if (temp.get(i).getSoDinhDanh() == getBankAccounts.get(j).getSTK()) {
                        getCustomerHave.add(temp.get(i));
                    }
                }
            }
        } else {
            for (int i = 0; i < getBankAccounts.size(); i++) {
                for (int j = 0; j < temp.size(); j++) {
                    if (temp.get(j).getSoDinhDanh() == getBankAccounts.get(i).getSTK()) {
                        getCustomerHave.add(temp.get(j));
                    }
                }
            }
        }
        return getCustomerHave;
    }

    // Requirement 6
    public void processTopUp(String path) {
        //code here
        try {
            File file = new File(path);
            Scanner sc = new Scanner(file);
            while (sc.hasNextLine()== true){
                String tempString = sc.nextLine();
                String[] tempArray = tempString.split(",");
                for(int i = 0; i< paymentObjects.size();i++){
                    // Nap tien cho Convenient Card
                    if(paymentObjects.get(i) instanceof ConvenientCard){
                        ConvenientCard tempCC = (ConvenientCard) paymentObjects.get(i);
                        if(tempArray[0].equals("CC") && tempCC.getIdCard().getSoDinhDanh() == Integer.parseInt(tempArray[1])){
                        tempCC.topUp(Integer.parseInt(tempArray[2]));
                        }
                    }else if(paymentObjects.get(i) instanceof BankAccount){         // Nap tien cho Bank Account
                        BankAccount tempBA = (BankAccount) paymentObjects.get(i);
                        if(tempArray[0].equals("BA") && tempBA.getSTK() == Integer.parseInt(tempArray[1])){
                            tempBA.topUp(Integer.parseInt(tempArray[2]));
                        }
                    }else if (paymentObjects.get(i) instanceof EWallet){            // Nap tien cho EWallet
                        EWallet tempEW = (EWallet) paymentObjects.get(i);
                        if(tempArray[0].equals("EW") && tempEW.getSDT() == Integer.parseInt(tempArray[1])){
                            tempEW.topUp(Integer.parseInt(tempArray[2]));
                        }
                    }
                }
            }
            sc.close();
        }catch (FileNotFoundException e){
            e.printStackTrace();
        }
    }
    // Requirement 7
    public ArrayList<Bill> getUnsuccessfulTransactions(String path) {
        //code here
        ArrayList <Bill> getUnsuccess = new ArrayList<Bill>();
        try {
            File file = new File(path);
            Scanner sc = new Scanner(file);
            
            while (sc.hasNextLine()== true){
                String tempString = sc.nextLine();
                String[] tempArray = tempString.split(",");

                switch(tempArray[3]){
                    case "CC":
                        for(Payment tempPay : paymentObjects){
                            if(tempPay instanceof ConvenientCard){
                                ConvenientCard tempCC = (ConvenientCard) tempPay;
                                if(tempCC.getIdCard().getSoDinhDanh() == Integer.parseInt(tempArray[4])
                                    && tempCC.pay(Double.parseDouble(tempArray[1]))==false){
                                        getUnsuccess.add(new Bill(Integer.parseInt(tempArray[0]), 
                                        Double.parseDouble(tempArray[1]), tempArray[2]));
                                }
                            }
                        }
                        break;
                    case "BA":
                        for(Payment tempPay : paymentObjects){
                            if(tempPay instanceof BankAccount){
                                BankAccount tempBA = (BankAccount) tempPay;
                                if(tempBA.getSTK() == Integer.parseInt(tempArray[4])
                                    && tempBA.pay(Double.parseDouble(tempArray[1]))==false){
                                        getUnsuccess.add(new Bill(Integer.parseInt(tempArray[0]), 
                                        Double.parseDouble(tempArray[1]), tempArray[2]));
                                }
                            }
                        }
                        break;
                    case "EW":
                        for(Payment tempPay : paymentObjects){
                            if(tempPay instanceof EWallet){
                                EWallet tempEW = (EWallet) tempPay;
                                if(tempEW.getSDT() == Integer.parseInt(tempArray[4])
                                    && tempEW.pay(Double.parseDouble(tempArray[1]))==false){
                                        getUnsuccess.add(new Bill(Integer.parseInt(tempArray[0]), 
                                        Double.parseDouble(tempArray[1]), tempArray[2]));
                                }
                            }
                        }
                        break;
                    default:
                        break;                                   
                }
            }
            sc.close();
        }catch (FileNotFoundException e){
            e.printStackTrace();
        }
        return getUnsuccess;
    }

    // Requirement 8   
    public ArrayList<BankAccount> getLargestPaymentByBA(String path) {
        //code here
        ArrayList <BankAccount> getLarges = new ArrayList<BankAccount>();
        HashMap <BankAccount, Double> table = new HashMap< BankAccount, Double>();
        try {
            File file = new File(path);
            Scanner sc = new Scanner(file);
            
            while (sc.hasNextLine()== true){
                String tempString = sc.nextLine();
                String[] tempArray = tempString.split(",");

                if(tempArray[3].equals("BA")){
                    for(Payment temPay : paymentObjects){
                        if(temPay instanceof BankAccount){
                            BankAccount tempBA = (BankAccount) temPay;
                            if(Integer.parseInt(tempArray[4])==tempBA.getSTK()){
                                if(tempBA.pay(Double.parseDouble(tempArray[1]))){
                                    if(!(table.containsKey(tempBA))){
                                        table.put(tempBA, 0.0);
                                    }else{
                                        table.replace(tempBA,table.get(tempBA)+ Double.parseDouble(tempArray[1]));         
                                    }                   
 
                                }
                                break; 
                            } 
                                  
                        }
                    }
                }
            }
            double max_count = 0.0;
            for (double value : table.values()) {
                if (value > max_count) {
                    max_count = value;
                }
            }
            for (Map.Entry<BankAccount, Double> entry : table.entrySet()) {
                if(entry.getValue()==max_count){
                    getLarges.add(entry.getKey());
                }
            }   
            sc.close();
        } catch (FileNotFoundException e){
            e.printStackTrace();
        }
        return getLarges;
    }
    

    //Requirement 9
    public void processTransactionWithDiscount(String path) {
        //code here
        try {
            File file = new File(path);
            Scanner sc = new Scanner(file);
            
            while (sc.hasNextLine()== true){
                String tempString = sc.nextLine();
                String[] tempArray = tempString.split(",");

                if(tempArray[3].equals("BA")){
                    for(Payment tempPay : paymentObjects){
                        if(tempPay instanceof BankAccount){
                            BankAccount tempBA = (BankAccount) tempPay;
                            if(Integer.parseInt(tempArray[4])==tempBA.getSTK()){
                                tempBA.pay(Double.parseDouble(tempArray[1])); 
                            }
                        }
                    }
                }
                if(tempArray[3].equals("CC")){
                    for(Payment tempPay : paymentObjects){
                        if(tempPay instanceof ConvenientCard){
                            ConvenientCard tempCC = (ConvenientCard) tempPay;
                            if(Integer.parseInt(tempArray[4])==tempCC.getIdCard().getSoDinhDanh()){
                                tempCC.pay(Double.parseDouble(tempArray[1])); 
                            } 
                        }
                    }
                }
 
                if(tempArray[3].equals("EW") && (tempArray[2].equals("Clothing")) && Double.parseDouble(tempArray[1])>500.0){
                    for(Payment tempPay : paymentObjects){
                        if(tempPay instanceof EWallet){
                            EWallet tempEW = (EWallet) tempPay;
                            if(tempEW.getSDT()==Integer.parseInt(tempArray[4])){
                                for(Payment temPay1 : paymentObjects){
                                    if(temPay1 instanceof ConvenientCard){
                                        ConvenientCard tempCC1 = (ConvenientCard) temPay1;
                                        if(tempCC1.getIdCard().getSDT()==tempEW.getSDT()){
                                            if((2023 - tempCC1.getIdCard().getNamSinh() < 18 
                                            && tempCC1.getIdCard().getGioiTinh().equals("Female")
                                            && Integer.parseInt(tempArray[4])==tempEW.getSDT()) 
                                            || (2023 - tempCC1.getIdCard().getNamSinh() < 20 
                                            && tempCC1.getIdCard().getGioiTinh().equals("Male") 
                                            && Integer.parseInt(tempArray[4])==tempEW.getSDT())){
                                                tempEW.pay(Double.parseDouble(tempArray[1])-(Double.parseDouble(tempArray[1])*0.15));
                                            }
                                        }
                                    }
                                }
                            }
                        }
                    }
                }else
                {
                    for(Payment tempPay : paymentObjects){
                        if(tempPay instanceof EWallet){
                            EWallet tempEW = (EWallet) tempPay;
                            if(Integer.parseInt(tempArray[4])==tempEW.getSDT()){
                                tempEW.pay(Double.parseDouble(tempArray[1])); 
                            } 
                        }
                    } 
                } 
            }
            sc.close();
        }catch(FileNotFoundException e){
            e.printStackTrace();
        }
    }
}

