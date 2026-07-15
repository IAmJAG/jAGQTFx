import importlib.metadata

C_OUTPUT_FILE = "requirements.txt"

def getTopLevelPackages():
    """Identifies top-level packages by finding those not listed as dependencies."""
    lAllDistributions = list(importlib.metadata.distributions())

    # Create a set of all packages that are listed as dependencies by others
    lDependencies = set()
    for lDist in lAllDistributions:
        lRequires = lDist.requires or []
        for lReq in lRequires:
            # Clean requirement string (e.g., 'requests (>=2.0)' -> 'requests')
            #lName = lReq.split(";")[0].split(">=")[0].split("==")[0].split("(")[0].strip().lower()            
            lDependencies.add(lReq.split(";")[0].split(">=")[0].split("==")[0].split("(")[0].strip().lower())

    # Filter: Keep only distributions that are NOT in the dependency set    
    lTopLevel = []
    for lDist in lAllDistributions:
        lName = lDist.metadata["Name"]
        if lName.lower() not in lDependencies:
            lTopLevel.append(f"{lName}")

    return sorted(lTopLevel)

def writeRequirements():
    lPackages = getTopLevelPackages()
    
    lList: list[str]
    with open(C_OUTPUT_FILE, "r") as lFile:
        lList = lFile.read().splitlines()
    
    # ndx: int = 0
    # while ndx < len(lList):        
    #     if lList[ndx].startswith("--"):  
    #         ndx += 1
    #         continue
    #     lList.pop(ndx)

    # lList.append("\n")

    for lEntry in lPackages:
        if lEntry in lList or lEntry == "pip": continue
        lList.append(lEntry)

    seen: set[str] = set()
    lList = [x for x in lList if not (x in seen or seen.add(x))]

    with open(C_OUTPUT_FILE, "w") as lFile:
        lFile.write("\n".join(lList))


if __name__ == "__main__":
    writeRequirements()
