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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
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
        self.ENCRYPTED_EXTENSION = java_str(AbPathData.getInstance().EXTENSION_SEP) + "abc"
        if "key" not in vars(self): self.key = None
    

    @java_hints(parent="ClassLoader", key="str")
    def __init__(self, parent, key):
        AbeClassLoader._java_defaults(self)
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        super(AbeClassLoader, self).__init__(parent)
        AbeClassLoader._init_fields(self)
        self.key = key
        AbeClassLoader.PATH = (_js if [_js for _js in (URLGLOBALS.getWebappPath(),)][0] is not None else "null") + "WEB-INF/classes/"
    

    @java_hints(name="str")
    def findLoadedClass1(self, name):
        return AbeClassLoader.classes.get(name)
    

    # throws ClassNotFoundException
    @java_hints(name="str")
    def loadClass_j1(self, name):
        with self._lock:
            return AbeClassLoader.__dict__["_loadClass_j1_unlocked"].__get__(self, AbeClassLoader)(name)

    @java_hints(name="str")
    def _loadClass_j1_unlocked(self, name):
        return self.loadClass(name, False)
    

    # throws ClassNotFoundException
    @java_hints(name="str", resolve="bool")
    def loadClass_j2(self, name, resolve):
        with self._lock:
            return AbeClassLoader.__dict__["_loadClass_j2_unlocked"].__get__(self, AbeClassLoader)(name, resolve)

    @java_hints(name="str", resolve="bool")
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
                    logBuffer.add(LogFactory.getInstance("Failed to Load Class: " + (name if name is not None else "null") + "\nwith: " + (loadedWith if loadedWith is not None else "null"), self, self.LOAD_CLASS, e))
                except Exception as e:
                    logBuffer.add(LogFactory.getInstance("Failed to Load Class: " + (name if name is not None else "null") + "\nwith: " + (loadedWith if loadedWith is not None else "null"), self, self.LOAD_CLASS, e))
                except RuntimeError as e:
                    logBuffer.add(LogFactory.getInstanceF("NoClassDefFoundError Failed Loaded Class: " + (name if name is not None else "null") + "\nwith: " + (loadedWith if loadedWith is not None else "null"), self, self.LOAD_CLASS))
                classBytes = self.loadClassBytesFromFile(name)
                if classBytes is None:
                    raise ImportError("My Bytes not loaded for: " + (name if name is not None else "null") + "\nwith: " + "loadClassBytes")
                myClass = self.defineClass(name, classBytes, 0, len(classBytes))
                if myClass is None:
                    raise ImportError("My Class Not Defineable for: " + (name if name is not None else "null") + "\nwith: " + "loadClassBytes")
                AbeClassLoader.classes.put(name, myClass)
            else:
                logBuffer.add(LogFactory.getInstanceF("Already Loaded: " + (name if name is not None else "null") + "\nwith: " + (loadedWith if loadedWith is not None else "null"), self, self.LOAD_CLASS))
            self.resolveClass(myClass)
            return myClass
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().LOADERERROR):
                logBuffer.logAll()
                self.logUtil.put("Failure loading: " + (name if name is not None else "null") + "\nwith: " + (loadedWith if loadedWith is not None else "null"), self, self.LOAD_CLASS, e)
            return None

    def loadClass(self, *args):
        implementation = AbeClassLoader.__dict__.get("loadClass_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, AbeClassLoader)(*args)
        return super(AbeClassLoader, self).loadClass(*args)
    

    @java_hints(name="str")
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
            cname = (AbeClassLoader.PATH if AbeClassLoader.PATH is not None else "null") + (_js if [_js for _js in (name.replace('.', AbPathData.getInstance().SEPARATORCHAR),)][0] is not None else "null") + (self.ENCRYPTED_EXTENSION if self.ENCRYPTED_EXTENSION is not None else "null")
            in_ = FileInputStream(cname)
            decrypted = self.abCryptUtil.decrypt(in_, self.key)
            return decrypted
        except OSError as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().LOADERERROR):
                self.logUtil.put("(Before LogBuffer Output) Failure loading Encrypted: " + (name if name is not None else "null") + " File: " + (cname if cname is not None else "null"), "AbeClassLoader", "loadClassBytes", e)
            StreamUtil.getInstance().close(in_)
        except Exception as e:
            loadedWith = "loadClassBytes"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().LOADERERROR):
                self.logUtil.put("(Before LogBuffer Output) Failed to Loaded Class: " + (name if name is not None else "null") + " File: " + (cname if cname is not None else "null") + "\nwith: " + (loadedWith if loadedWith is not None else "null"), self, "loadClassBytes", e)
        except RuntimeError as e:
            loadedWith = "loadClassBytes"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().LOADERERROR):
                self.logUtil.putF("(Before LogBuffer Output) NoClassDefFoundError Failed Loaded Class: " + (name if name is not None else "null") + " File: " + (cname if cname is not None else "null") + "\nwith: " + (loadedWith if loadedWith is not None else "null"), self, "loadClassBytes")
        return None
    

    # throws ClassNotFoundException
    @java_hints(name="str", resolve="bool")
    def oldLoadClass(self, name, resolve):
        with self._lock:
            return AbeClassLoader.__dict__["_oldLoadClass_unlocked"].__get__(self, AbeClassLoader)(name, resolve)

    @java_hints(name="str", resolve="bool")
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
                        self.logUtil.putF("Failed Loaded Class: " + (name if name is not None else "null") + " with: " + (loadedWith if loadedWith is not None else "null"), self, self.LOAD_CLASS)
                except Exception as e:
                    if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().LOADER):
                        self.logUtil.putF("Failed Loaded Class: " + (name if name is not None else "null") + " with: " + (loadedWith if loadedWith is not None else "null"), self, self.LOAD_CLASS)
                except RuntimeError as e:
                    if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().LOADER):
                        self.logUtil.putF("Failed Loaded Class: " + (name if name is not None else "null") + " with: " + (loadedWith if loadedWith is not None else "null"), self, self.LOAD_CLASS)
                loadedWith = "loadClassBytes"
                classBytes = self.loadClassBytesFromFile(name)
                if classBytes is None:
                    raise ImportError("Bytes not loaded for: " + (name if name is not None else "null"))
                myClass = self.defineClass(name, classBytes, 0, len(classBytes))
                if myClass is None:
                    raise ImportError("Class Not Defineable for: " + (name if name is not None else "null"))
                AbeClassLoader.classes.put(name, myClass)
            else:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().LOADER):
                    self.logUtil.putF("Already Loaded: " + (name if name is not None else "null") + " with: " + (loadedWith if loadedWith is not None else "null"), self, self.LOAD_CLASS)
            self.resolveClass(myClass)
            return myClass
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().LOADERERROR):
                self.logUtil.put("Failure loading: " + (name if name is not None else "null"), "AbeClassLoader", self.LOAD_CLASS, e)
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

