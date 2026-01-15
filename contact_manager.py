import sys

# ==========================================
# 1. DATA MODELS
# ==========================================

class Contact:
    """
    Represents the data payload.
    Separating data (Contact) from structure (Node) allows for 
    better modularity and separation of concerns.
    """
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone

    def __str__(self):
        return f"{self.name} - {self.phone}"


class Node:
    """
    Node for the Doubly Linked List.
    Contains pointers to both Previous and Next nodes.
    """
    def __init__(self, data):
        self.data = data  # Stores a Contact object
        self.prev = None
        self.next = None


# ==========================================
# 2. DATA STRUCTURES
# ==========================================

class DoublyLinkedList:
    """
    Custom implementation of a Doubly Linked List.
    Allows for O(1) appending at the tail (if tail pointer is maintained)
    and bidirectional traversal.
    """
    def __init__(self):
        self.head = None
        self.tail = None

    def append(self, contact):
        """Adds a new contact to the end of the list."""
        new_node = Node(contact)
        
        # Case 1: List is empty
        if not self.head:
            self.head = new_node
            self.tail = new_node
        else:
            # Case 2: Link new node to current tail
            self.tail.next = new_node
            new_node.prev = self.tail
            self.tail = new_node  # Update tail pointer

    def display_forward(self):
        """Traverses from Head to Tail O(n)"""
        current = self.head
        if not current:
            print("  [List is empty]")
            return
        
        print("--- Contacts (A-Z Order) ---")
        while current:
            print(f"  {current.data}")
            current = current.next

    def display_backward(self):
        """Traverses from Tail to Head O(n)"""
        current = self.tail
        if not current:
            print("  [List is empty]")
            return
        
        print("--- Contacts (Reverse Order) ---")
        while current:
            print(f"  {current.data}")
            current = current.prev


# ==========================================
# 3. SYSTEM LOGIC (ALGORITHMS)
# ==========================================

class ContactManager:
    def __init__(self):
        # Primary Storage: Doubly Linked List for sequential access
        self.contact_list = DoublyLinkedList()
        
        # Secondary Index: Hash Table (Dict) for O(1) exact lookup
        # Maps 'name' -> Contact Object
        self.contact_map = {}

    def add_contact(self, name, phone):
        # 1. Create the Contact Object
        new_contact = Contact(name, phone)
        
        # 2. Add to Linked List (for ordering)
        self.contact_list.append(new_contact)
        
        # 3. Add to Hash Table (for fast lookup)
        # Note: In a real app, we should handle duplicate names here.
        self.contact_map[name] = new_contact
        print(f"Contact '{name}' added successfully.")

    def search_exact(self, name):
        """
        Uses Hash Table for O(1) Lookup.
        Far more efficient than iterating the list.
        """
        if name in self.contact_map:
            print(f"Found: {self.contact_map[name]}")
        else:
            print("Contact not found.")

    def search_substring(self, keyword):
        """
        Implements Naive String Matching Algorithm.
        Worst case complexity: O(n * m) where n is list length, m is name length.
        """
        print(f"Searching for matches containing '{keyword}'...")
        current = self.contact_list.head
        found_any = False

        while current:
            contact_name = current.data.name
            
            # --- NAIVE STRING MATCHING ALGORITHM ---
            # We manually check if 'keyword' exists inside 'contact_name'
            # without using Python's "in" operator, to demonstrate the algorithm.
            if self._naive_match(contact_name, keyword):
                print(f"  Match found: {current.data}")
                found_any = True
            
            current = current.next
        
        if not found_any:
            print("  No matches found.")

    def _naive_match(self, text, pattern):
        """
        Helper: Manually implements the substring check logic.
        """
        n = len(text)
        m = len(pattern)
        
        # Loop through text
        for i in range(n - m + 1):
            j = 0
            
            # Check for pattern match at current index i
            while j < m:
                if text[i + j].lower() != pattern[j].lower(): # Case-insensitive comparison
                    break
                j += 1
            
            # If j reached the length of pattern, we found a match
            if j == m:
                return True
        return False


# ==========================================
# 4. USER INTERFACE (MENU)
# ==========================================

def main():
    system = ContactManager()

    while True:
        print("\n=== CONTACT MANAGEMENT SYSTEM ===")
        print("1. Add Contact")
        print("2. Search by Keyword (Substring)")
        print("3. Search by Exact Name (Hash Table)")
        print("4. View All (Forward)")
        print("5. View All (Backward)")
        print("6. Exit")
        
        choice = input("Enter option: ")

        if choice == '1':
            name = input("Name: ")
            phone = input("Phone: ")
            system.add_contact(name, phone)
        elif choice == '2':
            kw = input("Search keyword: ")
            system.search_substring(kw)
        elif choice == '3':
            name = input("Enter exact name: ")
            system.search_exact(name)
        elif choice == '4':
            system.contact_list.display_forward()
        elif choice == '5':
            system.contact_list.display_backward()
        elif choice == '6':
            print("Exiting...")
            sys.exit()
        else:
            print("Invalid option, please try again.")

if __name__ == "__main__":
    main()