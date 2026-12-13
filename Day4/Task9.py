# Gen AI
# chain = pobj|llm_obj
# -----
# chain('What is generator? explain in 3 bullet points') // callable


# Task
# -------




import time

class product_test:
  def __init__(self,vName,vGST):
    self.vName = vName
    self.vGST = vGST
    print(f'Vendor - {self.vName} Enrollment is Done')
  def billing(self,pName,pCost=0.0,pQty=0):
    self.pName = pName
    self.pCost = pCost
    self.pQty = pQty
    self.total = self.pCost * self.pQty
    self.tax = self.total * 0.18
    self.gs = self.total + self.tax
    with open('product_info.log','a') as wobj:
      wobj.write(f'Vendor:{self.vName}\t GST:{self.vGST}\t')
      wobj.write(f'Product:{self.pName}\t BillingCost(include GST):{self.gs}\t')
      wobj.write(f'Billing date:{time.ctime()}\n')



vobj1 = product_test('KLabs','GST123')



vobj1.billing('switch',1000,3)


vobj1.billing('router',1250.32,6)


vobj1.billing('SANdevices',5000,2)


vobj2 = product_test('KeySights','GST423')
vobj2.billing('router',500,8)


vobj1.billing('pX',4000,7)


vobj2.billing('SANdevices',3500,5)


