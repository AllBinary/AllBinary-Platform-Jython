# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
# 
# By agreeing to this license you and any business entity you represent are
# legally bound to the AllBinary Open License Version 1 legal agreement.
# 
# You may obtain the AllBinary Open License Version 1 legal agreement from
# AllBinary or the root directory of AllBinary's AllBinary Platform repository.
# 
# Created By: Travis Berthelot
#  
# Generated Code Do Not Modify
# package org.allbinary.logic.system.loader

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
import threading
from ab.java.lang.ClassLoader import ClassLoader
from ab.java.lang.JavaRuntimeStatic import lazy_static


@java_inherited_overloads
class AbeClassLoader(ClassLoader):
    classes = None
    PATH = None
    _lock = threading.RLock()
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("abCryptUtil", None)
        vars(self).setdefault("LOAD_CLASS", None)
        vars(self).setdefault("ENCRYPTED_EXTENSION", None)
        vars(self).setdefault("key", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        from ab.org.allbinary.logic.system.security.AbCryptUtil import AbCryptUtil
        self.logUtil = LogUtil.getInstance()
        self.abCryptUtil = AbCryptUtil.getInstance()
        self.LOAD_CLASS = "loadClass"
        self.ENCRYPTED_EXTENSION = unicode(AbPathData.getInstance().EXTENSION_SEP) + "abc"
        if "key" not in vars(self): self.key = None
    

    def __init__(self, parent, key):
        AbeClassLoader._java_defaults(self)
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        super(AbeClassLoader, self).__init__(parent)
        AbeClassLoader._init_fields(self)
        self.key = key
        AbeClassLoader.PATH = unicode(URLGLOBALS.getWebappPath()) + "WEB-INF/classes/"
    

    def findLoadedClass1(self, name):
        return AbeClassLoader.classes.get(name)
    

    # throws ClassNotFoundException
    def loadClass_j1(self, name):
        with self._lock:
            return AbeClassLoader.__dict__["_loadClass_j1_unlocked"].__get__(self, AbeClassLoader)(name)

    def _loadClass_j1_unlocked(self, name):
        return self.loadClass(name, False)
    

    # throws ClassNotFoundException
    def loadClass_j2(self, name, resolve):
        with self._lock:
            return AbeClassLoader.__dict__["_loadClass_j2_unlocked"].__get__(self, AbeClassLoader)(name, resolve)

    def _loadClass_j2_unlocked(self, name, resolve):
        from ab.org.allbinary.logic.communication.log.LogBuffer import LogBuffer
        from ab.org.allbinary.logic.communication.log.LogFactory import LogFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        loadedWith = "findLoadedClass1"
        logBuffer = LogBuffer()
        try:
            myClass = self.findLoadedClass1(name)
            if myClass is None:
                try:
                    loadedWith = "super.loadClass"
                    normalClass = java_super_call(super(AbeClassLoader, self), "loadClass", name, resolve)
                    if normalClass is not None:
                        return normalClass
                except ImportError as e:
                    logBuffer.add(LogFactory.getInstance("Failed to Load Class: " + name + "\nwith: " + loadedWith, self, self.LOAD_CLASS, e))
                except Exception as e:
                    logBuffer.add(LogFactory.getInstance("Failed to Load Class: " + name + "\nwith: " + loadedWith, self, self.LOAD_CLASS, e))
                except RuntimeError as e:
                    logBuffer.add(LogFactory.getInstanceF("NoClassDefFoundError Failed Loaded Class: " + name + "\nwith: " + loadedWith, self, self.LOAD_CLASS))
                classBytes = self.loadClassBytesFromFile(name)
                if classBytes is None:
                    raise ImportError("My Bytes not loaded for: " + name + "\nwith: " + "loadClassBytes")
                myClass = self.defineClass(name, classBytes, 0, len(classBytes))
                if myClass is None:
                    raise ImportError("My Class Not Defineable for: " + name + "\nwith: " + "loadClassBytes")
                AbeClassLoader.classes.put(name, myClass)
            else:
                logBuffer.add(LogFactory.getInstanceF("Already Loaded: " + name + "\nwith: " + loadedWith, self, self.LOAD_CLASS))
            self.resolveClass(myClass)
            return myClass
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().LOADERERROR):
                logBuffer.logAll()
                self.logUtil.put("Failure loading: " + name + "\nwith: " + loadedWith, self, self.LOAD_CLASS, e)
            return None

    def loadClass(self, *args):
        implementation = AbeClassLoader.__dict__.get("loadClass_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, AbeClassLoader)(*args)
        return super(AbeClassLoader, self).loadClass(*args)
    

    def loadClassBytesFromFile(self, name):
        from ab.java.io.FileInputStream import FileInputStream
        from ab.org.allbinary.logic.io.StreamUtil import StreamUtil
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        in_ = None
        cname = StringUtil.getInstance().EMPTY_STRING
        try:
            cname = unicode(AbeClassLoader.PATH) + name.replace('.', AbPathData.getInstance().SEPARATORCHAR) + self.ENCRYPTED_EXTENSION
            in_ = FileInputStream(cname)
            decrypted = self.abCryptUtil.decrypt(in_, self.key)
            return decrypted
        except OSError as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().LOADERERROR):
                self.logUtil.put("(Before LogBuffer Output) Failure loading Encrypted: " + name + " File: " + cname, "AbeClassLoader", "loadClassBytes", e)
            StreamUtil.getInstance().close(in_)
        except Exception as e:
            loadedWith = "loadClassBytes"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().LOADERERROR):
                self.logUtil.put("(Before LogBuffer Output) Failed to Loaded Class: " + name + " File: " + cname + "\nwith: " + loadedWith, self, "loadClassBytes", e)
        except RuntimeError as e:
            loadedWith = "loadClassBytes"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().LOADERERROR):
                self.logUtil.putF("(Before LogBuffer Output) NoClassDefFoundError Failed Loaded Class: " + name + " File: " + cname + "\nwith: " + loadedWith, self, "loadClassBytes")
        return None
    

    # throws ClassNotFoundException
    def oldLoadClass(self, name, resolve):
        with self._lock:
            return AbeClassLoader.__dict__["_oldLoadClass_unlocked"].__get__(self, AbeClassLoader)(name, resolve)

    def _oldLoadClass_unlocked(self, name, resolve):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        loadedWith = "findLoadedClass1"
        try:
            myClass = self.findLoadedClass1(name)
            if myClass is None:
                try:
                    loadedWith = "super.loadClass"
                    normalClass = java_super_call(super(AbeClassLoader, self), "loadClass", name, resolve)
                    if normalClass is not None:
                        return normalClass
                except ImportError as e:
                    if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().LOADER):
                        self.logUtil.putF("Failed Loaded Class: " + name + " with: " + loadedWith, self, self.LOAD_CLASS)
                except Exception as e:
                    if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().LOADER):
                        self.logUtil.putF("Failed Loaded Class: " + name + " with: " + loadedWith, self, self.LOAD_CLASS)
                except RuntimeError as e:
                    if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().LOADER):
                        self.logUtil.putF("Failed Loaded Class: " + name + " with: " + loadedWith, self, self.LOAD_CLASS)
                loadedWith = "loadClassBytes"
                classBytes = self.loadClassBytesFromFile(name)
                if classBytes is None:
                    raise ImportError("Bytes not loaded for: " + name)
                myClass = self.defineClass(name, classBytes, 0, len(classBytes))
                if myClass is None:
                    raise ImportError("Class Not Defineable for: " + name)
                AbeClassLoader.classes.put(name, myClass)
            else:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().LOADER):
                    self.logUtil.putF("Already Loaded: " + name + " with: " + loadedWith, self, self.LOAD_CLASS)
            self.resolveClass(myClass)
            return myClass
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().LOADERERROR):
                self.logUtil.put("Failure loading: " + name, "AbeClassLoader", self.LOAD_CLASS, e)
            return None
# from java.io.FileInputStream import FileInputStream
# from java.io.IOException import IOException
# from java.util.Map import Map
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogBuffer import LogBuffer
# from org.allbinary.logic.communication.log.LogFactory import LogFactory
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.io.StreamUtil import StreamUtil
# from org.allbinary.logic.io.path.AbPathData import AbPathData
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.system.security.AbCryptUtil import AbCryptUtil
# from org.allbinary.globals.URLGLOBALS import URLGLOBALS
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


def _AbeClassLoader_classes():
    from ab.java.util.Map import Map
    from ab.org.allbinary.logic.StdUtil import StdUtil
    return StdUtil.getInstance().createHashMap()

lazy_static(AbeClassLoader, "classes", _AbeClassLoader_classes)

