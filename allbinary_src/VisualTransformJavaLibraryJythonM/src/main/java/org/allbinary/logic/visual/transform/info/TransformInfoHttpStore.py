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
# package org.allbinary.logic.visual.transform.info

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.logic.visual.transform.info.TransformInfoHttp import TransformInfoHttp
from ab.org.allbinary.logic.visual.transform.info.TransformInfoHttpStoreInterface import TransformInfoHttpStoreInterface


@java_inherited_overloads
class TransformInfoHttpStore(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(TransformInfoHttp, TransformInfoHttpStoreInterface))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()

    def __init__(self, *args):
        if len(args) == 2:
            TransformInfoHttpStore._constructor2(self, *args)
        elif len(args) == 3:
            TransformInfoHttpStore.__jconstructor3(self, *args)

    def __jconstructor3(self, *args):
        if True and (args[0] is None or any(base.__name__ == "HashMap" for base in type(args[0]).__mro__)) and (args[1] is None or any(base.__name__ == "HashMap" for base in type(args[1]).__mro__)) and (args[2] is None or any(base.__name__ == "PageContext" for base in type(args[2]).__mro__)):
            TransformInfoHttpStore._constructor3_1(self, *args)
        else:
            TransformInfoHttpStore._constructor3_2(self, *args)
    

    @java_hints(propertiesHashMap="HashMap", pageContext="PageContext")
    def _constructor2(self, propertiesHashMap, pageContext):
        TransformInfoHttpStore._java_defaults(self)
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        super(TransformInfoHttpStore, self).__init__(propertiesHashMap, pageContext, True)
        TransformInfoHttpStore._init_fields(self)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            self.logUtil.putF("Properties HashMap: " + (_js if [_js for _js in (unicode(propertiesHashMap),)][0] is not None else "null"), self, self.commonStrings.CONSTRUCTOR)
    

    @java_hints(databaseHashMap="HashMap", propertiesHashMap="HashMap", pageContext="PageContext")
    def _constructor3_1(self, databaseHashMap, propertiesHashMap, pageContext):
        TransformInfoHttpStore._java_defaults(self)
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        super(TransformInfoHttpStore, self).__init__(databaseHashMap, propertiesHashMap, pageContext)
        TransformInfoHttpStore._init_fields(self)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            stringBuffer = StringMaker()
            stringBuffer.append("Database HashMap: ")
            stringBuffer.append(unicode(databaseHashMap))
            stringBuffer.append("\nProperties HashMap: ")
            stringBuffer.append(unicode(propertiesHashMap))
            self.logUtil.putF(unicode(stringBuffer), self, "Constructor(HashMap, HashMap , PageContext)")
        self.setStoreName(databaseHashMap.get(StoreFrontData.getInstance().NAME))
    

    @java_hints(storeFrontInterface="StoreFrontInterface", propertiesHashMap="HashMap", pageContext="PageContext")
    def _constructor3_2(self, storeFrontInterface, propertiesHashMap, pageContext):
        TransformInfoHttpStore._java_defaults(self)
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        super(TransformInfoHttpStore, self).__init__(propertiesHashMap, pageContext)
        TransformInfoHttpStore._init_fields(self)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            self.logUtil.putF("Properties HashMap: " + (_js if [_js for _js in (unicode(propertiesHashMap),)][0] is not None else "null"), self, self.commonStrings.CONSTRUCTOR)
        self.setStoreName(storeFrontInterface.getName())
    

    # throws Exception
    def getPath(self):
        from ab.org.allbinary.globals.FREEBLISKET_PATH_GLOBALS import FREEBLISKET_PATH_GLOBALS
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append(URLGLOBALS.getMainPath())
        stringBuffer.append(FREEBLISKET_PATH_GLOBALS.getInstance().XSLPATH)
        stringBuffer.append(self.getStoreName())
        stringBuffer.append(AbPathData.getInstance().SEPARATOR)
        return unicode(stringBuffer)
    

    # throws Exception
    def getTemplateFilePath(self):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        return AbPath(self.getPath(), self.getTemplateFile())
    

    # throws Exception
    def getObjectConfigFilePath(self):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        return AbPath(self.getPath(), self.getObjectConfigFile())
    

    # throws Exception
    def getDataFilePath(self):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        return AbPath(self.getPath(), self.getDataFile())
    

    @java_hints(value="str")
    def setStoreName(self, value):
        java_super_call(super(TransformInfoHttpStore, self), "setStoreName", value)
    

    def getStoreName(self):
        return java_super_call(super(TransformInfoHttpStore, self), "getStoreName")
# from java.util.HashMap import HashMap
# from javax.servlet.jsp.PageContext import PageContext
# from org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
# from org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
# from org.allbinary.globals.FREEBLISKET_PATH_GLOBALS import FREEBLISKET_PATH_GLOBALS
# from org.allbinary.globals.URLGLOBALS import URLGLOBALS
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.allbinary.logic.io.path.AbPathData import AbPathData
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


