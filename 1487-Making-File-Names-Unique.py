class Solution:
    def getFolderNames(self, names: list[str]) -> list[str]:
        output = []
        hash_filename_occurrence = {}

        for filename in names:

            if filename in hash_filename_occurrence:
                k = hash_filename_occurrence[filename]

                foldername = filename + "(" + str(k) + ")"

                while foldername in hash_filename_occurrence:
                    k += 1
                    foldername = filename + "(" + str(k) + ")"

                hash_filename_occurrence[filename] = k + 1
                hash_filename_occurrence[foldername] = 1
                output.append(foldername)

            else:
                hash_filename_occurrence[filename] = 1
                output.append(filename)

        return output