
from typing import Dict

dict_1:Dict[str,int]={"Ram":17,"Hari":18,"Sita":16}
dict_2:Dict[str,int]={"Ram":17,"Khantul":18,"Redendra":16}
dict_merged:Dict[str,int]=dict_1|dict_2
print(dict_merged)


