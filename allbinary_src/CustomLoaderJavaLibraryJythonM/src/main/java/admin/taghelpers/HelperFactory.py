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
# package admin.taghelpers

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class HelperFactory(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    def __init__(self):
        HelperFactory._init_fields(self)
    

    # throws LicensingException
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @staticmethod
    @java_hints(abeClientInformation="AbeClientInformationInterface", factoryName="str", className="str", hashMap="HashMap", httpServletRequest="HttpServletRequest")
    def getInstance_j5_1(abeClientInformation, factoryName, className, hashMap, httpServletRequest):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.system.loader.AbeFactory import AbeFactory
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        logUtil = LogUtil.getInstance()
        try:
            params = [None] * (2)
            classes = [None] * (2)
            abeFactory = AbeFactory.getInstance()
            classes[0] = type(hashMap)
            classes[1] = abeFactory.getClass(abeClientInformation, "javax.servlet.http.HttpServletRequest")
            params[0] = hashMap
            params[1] = httpServletRequest
            anyType = abeFactory.getInstance(abeClientInformation, className, classes, params)
            return anyType
        except LicensingException as e:
            error = "Failed To Get Instance Args: HashMap=" + (_js if [_js for _js in (unicode(hashMap),)][0] is not None else "null") + " HttpServletRequest=" + java_str(httpServletRequest)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPERFACTORYERROR):
                logUtil.put(error, (factoryName if factoryName is not None else "null") + "->HelperFactory", "getInstance(String, String, HashMap, PageContext)", e)
            raise e
        except Exception as e:
            error = "Failed To Get Instance"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPERFACTORYERROR):
                logUtil.put(error, (factoryName if factoryName is not None else "null") + "->HelperFactory", "getInstance(String, String, HashMap, PageContext)", e)
            return None
    

    # throws LicensingException
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @staticmethod
    @java_hints(abeClientInformation="AbeClientInformationInterface", factoryName="str", className="str", hashMap="HashMap", pageContext="PageContext")
    def getInstance_j5_2(abeClientInformation, factoryName, className, hashMap, pageContext):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.system.loader.AbeFactory import AbeFactory
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        logUtil = LogUtil.getInstance()
        try:
            params = [None] * (2)
            classes = [None] * (2)
            abeFactory = AbeFactory.getInstance()
            classes[0] = type(hashMap)
            classes[1] = abeFactory.getClass(abeClientInformation, "javax.servlet.jsp.PageContext")
            params[0] = hashMap
            params[1] = pageContext
            anyType = abeFactory.getInstance(abeClientInformation, className, classes, params)
            return anyType
        except LicensingException as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPERFACTORYERROR):
                error = "Failed To Get Instance Args: HashMap=" + (_js if [_js for _js in (unicode(hashMap),)][0] is not None else "null") + " PageContext=" + java_str(pageContext)
                logUtil.put(error, (factoryName if factoryName is not None else "null") + "->HelperFactory", "getInstance(String, String, HashMap, PageContext)", e)
            raise e
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPERFACTORYERROR):
                commonStrings = CommonStrings.getInstance()
                logUtil.put(commonStrings.EXCEPTION, (factoryName if factoryName is not None else "null") + "->HelperFactory", "getInstance(String, String, HashMap, PageContext)", e)
            return None
    

    # throws LicensingException
    @staticmethod
    @java_hints(abeClientInformation="AbeClientInformationInterface", factoryName="str", className="str", hashMap="HashMap", specialhashMap="HashMap", pageContext="PageContext")
    def getInstance_j6(abeClientInformation, factoryName, className, hashMap, specialhashMap, pageContext):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.system.loader.AbeFactory import AbeFactory
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        logUtil = LogUtil.getInstance()
        try:
            params = [None] * (3)
            classes = [None] * (3)
            abeFactory = AbeFactory.getInstance()
            classes[0] = type(hashMap)
            classes[1] = type(specialhashMap)
            classes[2] = abeFactory.getClass(abeClientInformation, "javax.servlet.jsp.PageContext")
            params[0] = hashMap
            params[1] = specialhashMap
            params[2] = pageContext
            anyType = abeFactory.getInstance(abeClientInformation, className, classes, params)
            return anyType
        except LicensingException as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPERFACTORYERROR):
                error = "Failed To Get Instance Args: HashMap=" + (_js if [_js for _js in (unicode(hashMap),)][0] is not None else "null") + " PageContext=" + java_str(pageContext)
                logUtil.put(error, (factoryName if factoryName is not None else "null") + "->HelperFactory", "getInstance(String, String, HashMap, PageContext)", e)
            raise e
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPERFACTORYERROR):
                commonStrings = CommonStrings.getInstance()
                logUtil.put(commonStrings.EXCEPTION, (factoryName if factoryName is not None else "null") + "->HelperFactory", "getInstance(String, String, HashMap, PageContext)", e)
            return None
    

    # throws LicensingException
    @staticmethod
    @java_hints(abeClientInformation="AbeClientInformationInterface", factoryName="str", className="str")
    def getInstance_j3(abeClientInformation, factoryName, className):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.system.loader.AbeFactory import AbeFactory
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        logUtil = LogUtil.getInstance()
        try:
            anyType = AbeFactory.getInstance().getInstance(abeClientInformation, className)
            return anyType
        except LicensingException as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPERFACTORYERROR):
                commonStrings = CommonStrings.getInstance()
                logUtil.put(commonStrings.EXCEPTION, (factoryName if factoryName is not None else "null") + "->HelperFactory", "getInstance(String, String, HashMap, PageContext)", e)
            raise e
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPERFACTORYERROR):
                commonStrings = CommonStrings.getInstance()
                logUtil.put(commonStrings.EXCEPTION, (factoryName if factoryName is not None else "null") + "->HelperFactory", "getInstance(String, String, HashMap, PageContext)", e)
            return None

    @staticmethod
    def getInstance(*args):
        if len(args) == 5 and True and (args[0] is None or any(base.__name__ == "AbeClientInformationInterface" for base in type(args[0]).__mro__)) and (args[1] is None or isinstance(args[1], basestring)) and (args[2] is None or isinstance(args[2], basestring)) and (args[3] is None or any(base.__name__ == "HashMap" for base in type(args[3]).__mro__)) and (args[4] is None or any(base.__name__ == "HttpServletRequest" for base in type(args[4]).__mro__)):
            return HelperFactory.getInstance_j5_1(*args)
        if len(args) == 5:
            return HelperFactory.getInstance_j5_2(*args)
        return getattr(HelperFactory, "getInstance_j" + unicode(len(args)))(*args)
# from java.util.HashMap import HashMap
# from javax.servlet.http.HttpServletRequest import HttpServletRequest
# from javax.servlet.jsp.PageContext import PageContext
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.system.loader.AbeFactory import AbeFactory
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


