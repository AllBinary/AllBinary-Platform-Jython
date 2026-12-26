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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import threading
from ab.java.lang.ClassLoader import ClassLoader
from ab.java.lang.JavaRuntimeStatic import lazy_static


class AbeFactory(object):
    instance = None
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.useCustomLoader = False
    

    @staticmethod
    def getInstance_j0():
        return AbeFactory.instance
    

    def __init__(self):
        AbeFactory._init_fields(self)
    

    # throws LicensingException
    @java_hints(abeClientInformation="AbeClientInformationInterface", className="str")
    def getInstance_j2(self, abeClientInformation, className):
        with self._lock:
            return AbeFactory.__dict__["_getInstance_j2_unlocked"].__get__(self, AbeFactory)(abeClientInformation, className)

    @java_hints(abeClientInformation="AbeClientInformationInterface", className="str")
    def _getInstance_j2_unlocked(self, abeClientInformation, className):
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            return self.getClass(abeClientInformation, className)()
        except LicensingException as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().LOADERERROR):
                self.logUtil.put("Failure for: " + (className if className is not None else "null"), self, "getInstance(classname)", e)
            raise e
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().LOADERERROR):
                self.logUtil.put("Failure for: " + (className if className is not None else "null"), self, "getInstance(classname)", e)
            return None
    

    # throws LicensingException
    @java_hints(abeClientInformation="AbeClientInformationInterface", className="str", classes="list[type]", params="list[object]")
    def getInstance_j4(self, abeClientInformation, className, classes, params):
        with self._lock:
            return AbeFactory.__dict__["_getInstance_j4_unlocked"].__get__(self, AbeFactory)(abeClientInformation, className, classes, params)

    @java_hints(abeClientInformation="AbeClientInformationInterface", className="str", classes="list[type]", params="list[object]")
    def _getInstance_j4_unlocked(self, abeClientInformation, className, classes, params):
        from ab.org.allbinary.logic.system.loader.WebappClassLoaderInfo import WebappClassLoaderInfo
        from ab.org.allbinary.logic.system.loader.AbeClassLoader import AbeClassLoader
        from ab.org.allbinary.logic.java.anyType.ConstructorUtil import ConstructorUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.system.security.AbKeys import AbKeys
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        constructor = None
        try:
            parent = WebappClassLoaderInfo.getLoader()
            if self.useCustomLoader:
                loader = AbeClassLoader(parent, AbKeys.getInstance().getKey(abeClientInformation, className))
                myClass = loader.loadClass(className)
                constructor = myClass.getConstructor(classes)
                return constructor.newInstance(params)
            else:
                myClass = parent.loadClass(className)
                constructor = myClass.getConstructor(classes)
                return constructor.newInstance(params)
        except LicensingException as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().LOADERERROR):
                stringBuffer = StringMaker()
                stringBuffer.append("Failure for: ")
                stringBuffer.append(className)
                stringBuffer.append(CommonSeps.getInstance().SPACE)
                stringBuffer.append(ConstructorUtil.view(constructor, CommonSeps.getInstance().NEW_LINE))
                self.logUtil.put(unicode(stringBuffer), self, "getInstance(className,params)", e)
            raise e
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().LOADERERROR):
                stringBuffer = StringMaker()
                stringBuffer.append("Failure for: ")
                stringBuffer.append(className)
                stringBuffer.append(CommonSeps.getInstance().SPACE)
                stringBuffer.append(ConstructorUtil.view(constructor, CommonSeps.getInstance().NEW_LINE))
                self.logUtil.put(unicode(stringBuffer), self, "getInstance(className,params)", e)
            return None

    def getInstance(self=None, *args):
        if self is None and not args: return AbeFactory.getInstance_j0()
        implementation = AbeFactory.__dict__.get("getInstance_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, AbeFactory)(*args)
        return super(AbeFactory, self).getInstance(*args)
    

    # throws LicensingException
    @java_hints(abeClientInformation="AbeClientInformationInterface", className="str")
    def getClass(self, abeClientInformation, className):
        with self._lock:
            return AbeFactory.__dict__["_getClass_unlocked"].__get__(self, AbeFactory)(abeClientInformation, className)

    @java_hints(abeClientInformation="AbeClientInformationInterface", className="str")
    def _getClass_unlocked(self, abeClientInformation, className):
        from ab.org.allbinary.logic.system.loader.WebappClassLoaderInfo import WebappClassLoaderInfo
        from ab.org.allbinary.logic.system.loader.AbeClassLoader import AbeClassLoader
        from ab.org.allbinary.logic.system.security.AbKeys import AbKeys
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            parent = WebappClassLoaderInfo.getLoader()
            if self.useCustomLoader:
                loader = AbeClassLoader(parent, AbKeys.getInstance().getKey(abeClientInformation, className))
                c = loader.loadClass(className)
                return c
            else:
                c = parent.loadClass(className)
                return c
        except LicensingException as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().LOADERERROR):
                self.logUtil.put("Failure for: " + (className if className is not None else "null"), self, "getClass(className)", e)
            raise e
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().LOADERERROR):
                self.logUtil.put("Failure for: " + (className if className is not None else "null"), self, "getClass(className)", e)
            return None
# from java.lang.reflect.Constructor import Constructor
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.java.anyType.ConstructorUtil import ConstructorUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.system.security.AbKeys import AbKeys
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


def _AbeFactory_instance():
    return AbeFactory()

lazy_static(AbeFactory, "instance", _AbeFactory_instance)

