import os
import ast
import inspect

gloc=f"{"\\".join(__file__.split("\\")[:3])}\\Documents\\Datastore"
caller=inspect.stack()[-1].filename.split("\\")[-1].split(".")[0]
lloc=f"{"\\".join(__file__.split("\\")[:3])}\\Documents\\Datastore\\{caller}"
loc=lloc

if not os.path.exists(gloc):
	os.system("mkdir "+gloc)
if not os.path.exists(lloc):
	os.system("mkdir "+lloc)

def g():
	global loc
	loc=gloc

def l():
	global loc
	loc=lloc
	if not os.path.exists(lloc):
		os.system("mkdir "+lloc)

def exists(key):
	if os.path.exists(f"{loc}\\{key}.txt"):
		with open(f"{loc}\\{key}.txt","r",encoding="utf-8") as tf:
			t = tf.read()[:3]
			if t == "<i>":
				return True,int
			elif t == "<s>":
				return True,str
			elif t == "<f>":
				return True,float
			elif t == "<n>":
				return True,None
			elif t == "<l>":
				return True,list
			elif t == "<d>":
				return True,dict
			elif t == "<t>":
				return True,tuple
			else:
				return False,None
	else:
		return False,None

def create(key,t=None):
	if not exists(key)[0]:
		with open(f"{loc}\\{key}.txt","w",encoding="utf-8") as tf:
			if t == int:
				tf.write("<i>0")
			elif t == str:
				tf.write("<s>")
			elif t == float:
				tf.write("<f>0.0")
			elif t == None:
				tf.write("<n>")
			elif t == list:
				tf.write("<l>[]")
			elif t == dict:
				tf.write("<d>{}")
			elif t == tuple:
				tf.write("<t>()")

def write(key,content):
	if type(content) is int:
		c = "<i>"+str(content)
	elif type(content) is str:
		c = "<s>"+content
	elif type(content) is float:
		c = "<f>"+str(content)
	elif content is None:
		c = "<n>"
	elif type(content) is list:
		c = "<l>"+str(content)
	elif type(content) is dict:
		c = "<d>"+str(content)
	elif type(content) is tuple:
		c = "<t>"+str(content)
	with open(f"{loc}\\{key}.txt","w",encoding="utf-8") as tf:
		tf.write(c)

def read(key,t=None):
	if not exists(key)[0]:
		with open(f"{loc}\\{key}.txt","w",encoding="utf-8") as tf:
			if t == int:
				tf.write("<i>0")
			elif t == str:
				tf.write("<s>")
			elif t == float:
				tf.write("<f>0.0")
			elif t == None:
				tf.write("<n>")
			elif t == list:
				tf.write("<l>[]")
			elif t == dict:
				tf.write("<d>{}")
			elif t == tuple:
				tf.write("<t>()")
	with open(f"{loc}\\{key}.txt","r",encoding="utf-8") as tf:
		content = tf.read()
		code = content[:3]
		content = content[3:]
	if code == "<i>":
		return int(content)
	elif code == "<s>":
		return content
	elif code == "<f>":
		return float(content)
	elif code == "<n>":
		return None
	elif code == "<l>":
		return ast.literal_eval(content)
	elif code == "<d>":
		return ast.literal_eval(content)
	elif code == "<t>":
		return ast.literal_eval(content)

def keylist():
	dirs = os.listdir(loc)
	ret = []
	for i in range(len(dirs)):
		dirl = dirs[i].split(".")
		name,ext = dirl[0],dirl[-1]
		if ext == "txt":
			ret.append(name)
	return ret

def delete(key):
	if os.path.exists(f"{loc}\\{key}.txt"):
		os.system(f"del {loc}\\{key}.txt")
		return True
	else:
		return False
