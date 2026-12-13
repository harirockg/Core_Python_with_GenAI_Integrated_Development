class CiscoDevice:
    # Class Attribute: Shared by all instances
    status = "Online"

# 1. Create multiple instances of the class
router1 = CiscoDevice()
router2 = CiscoDevice()
switch1 = CiscoDevice()

print(f"Initial State:")
print(f"Router 1 Status: {router1.status}")  # Accesses class attribute
print(f"Router 2 Status: {router2.status}")  # Accesses class attribute
print("-" * 30)

# 2. Create an Instance Attribute (Shadowing)
# This creates a 'status' attribute specifically for router1
router1.status = "Maintenance" 

print(f"After Router 1 is set to Maintenance:")
print(f"Router 1 Status: {router1.status}")  # Returns instance attribute: 'Maintenance'
print(f"Router 2 Status: {router2.status}")  # Still returns class attribute: 'Online'
print("-" * 30)

# 3. Modify the Class Attribute
# This changes the value for all instances that DON'T have their own instance attribute
CiscoDevice.status = "Offline"

print(f"After Class Status is set to Offline:")
print(f"Router 1 Status: {router1.status}")  # Still 'Maintenance' (Instance attribute takes priority)
print(f"Router 2 Status: {router2.status}")  # Now 'Offline' (Updated class attribute)
print(f"Switch 1 Status: {switch1.status}")   # Now 'Offline' (Updated class attribute)