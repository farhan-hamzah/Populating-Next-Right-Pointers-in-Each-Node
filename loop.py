class Solution:
    def connect(self, root: 'Optional[Node]') -> 'Optional[Node]':
        if not root or not root.left:
            return root
        
        # Hubungkan anak kiri ke anak kanan
        root.left.next = root.right
        
        # Hubungkan anak kanan ke anak kiri dari tetangga (jika ada)
        if root.next:
            root.right.next = root.next.left
        
        # Rekursi ke bawah
        self.connect(root.left)
        self.connect(root.right)
        
        return root
