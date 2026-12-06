class Solution:
    def findDuplicate(self, paths: list[str]) -> list[list[str]]:
        """
        i/p - list of directory info:
            - directory path (location of directory)
            - content(each file content in that directory)
        o/p - list of duplicate paths lists
        functionality - 
            - take out each item from paths and create a hashmap for content:file path
            - run a for loop on the key(content) in hashmap
            - if content matches with current file path, add current file + duplicate
                to a list called group, continue until all duplicates for current
                are added to the group
            - add current to a set to make sure the same file is not added to group again
            - append group to an output result
        """
        hash_paths_contents = {}
        output = []
        for file_path in paths:
            split_path = file_path.split( )
            for one_file in range(1, len(split_path)):
                content = split_path[one_file].split("(")
                content[1] = content[1][:-1]
                list_of_duplicates = split_path[0] + "/" + content[0]
                if content[1] in hash_paths_contents:
                    hash_paths_contents[content[1]].append(list_of_duplicates)
                else:
                    hash_paths_contents[content[1]] = [list_of_duplicates]
        
        for group in hash_paths_contents.values():
            if len(group) > 1:
                output.append(group)
        return output