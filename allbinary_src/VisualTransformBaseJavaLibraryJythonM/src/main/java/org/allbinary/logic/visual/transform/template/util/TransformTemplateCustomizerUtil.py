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
# package org.allbinary.logic.visual.transform.template.util

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class TransformTemplateCustomizerUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "CUSTOMIZER_NAME" not in vars(self): self.CUSTOMIZER_NAME = None
        if "BODY_VIEWNAMEKEY" not in vars(self): self.BODY_VIEWNAMEKEY = None
        if "TITLE_VIEWNAMEKEY" not in vars(self): self.TITLE_VIEWNAMEKEY = None
        if "GLOBALS_NEW" not in vars(self): self.GLOBALS_NEW = None
        if "GLOBALS_INSERT" not in vars(self): self.GLOBALS_INSERT = None
        if "GLOBALS_DELETE" not in vars(self): self.GLOBALS_DELETE = None
        if "GLOBALS_EDIT" not in vars(self): self.GLOBALS_EDIT = None
        if "GLOBALS_UPDATE" not in vars(self): self.GLOBALS_UPDATE = None
    

    @staticmethod
    def getInstance():
        return TransformTemplateCustomizerUtil.instance
    

    def __init__(self):
        from ab.org.allbinary.globals.GLOBALS2 import GLOBALS2
        from ab.org.allbinary.logic.visual.transform.info.CustomizerTransformInfoData import CustomizerTransformInfoData
        from ab.org.allbinary.logic.visual.transform.template.customizer.bodies.BodyData import BodyData
        from ab.org.allbinary.logic.visual.transform.template.customizer.widgets.title.TitleData import TitleData
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        TransformTemplateCustomizerUtil._init_fields(self)
        commonStrings = CommonStrings.getInstance()
        SPACE = CommonSeps.getInstance().SPACE
        self.CUSTOMIZER_NAME = (SPACE if SPACE is not None else "null") + (CustomizerTransformInfoData.NAME if CustomizerTransformInfoData.NAME is not None else "null")
        self.BODY_VIEWNAMEKEY = (SPACE if SPACE is not None else "null") + (_js if [_js for _js in (BodyData.getInstance().VIEWNAMEKEY,)][0] is not None else "null")
        self.TITLE_VIEWNAMEKEY = (SPACE if SPACE is not None else "null") + (_js if [_js for _js in (TitleData.getInstance().VIEWNAMEKEY,)][0] is not None else "null")
        self.GLOBALS_NEW = (GLOBALS2.NEW if GLOBALS2.NEW is not None else "null") + (SPACE if SPACE is not None else "null")
        self.GLOBALS_INSERT = (commonStrings.INSERT if commonStrings.INSERT is not None else "null") + (SPACE if SPACE is not None else "null")
        self.GLOBALS_DELETE = (commonStrings.DELETE if commonStrings.DELETE is not None else "null") + (SPACE if SPACE is not None else "null")
        self.GLOBALS_EDIT = (GLOBALS2.EDIT if GLOBALS2.EDIT is not None else "null") + (SPACE if SPACE is not None else "null")
        self.GLOBALS_UPDATE = (commonStrings.UPDATE if commonStrings.UPDATE is not None else "null") + (SPACE if SPACE is not None else "null")
    

    @java_hints(viewName="str", storeName="str")
    def getPageNameHack(self, viewName, storeName):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.string.regex.replace.Replace import Replace
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        SPACE = CommonSeps.getInstance().SPACE
        ONE_EMPTY_STRING_ARRAY = StringUtil.getInstance().ONE_EMPTY_STRING_ARRAY
        hashMap = StdUtil.getInstance().createHashMap()
        hashMap.put([(viewName if viewName is not None else "null") + (SPACE if SPACE is not None else "null")], ONE_EMPTY_STRING_ARRAY)
        hashMap.put([(storeName if storeName is not None else "null") + (SPACE if SPACE is not None else "null")], ONE_EMPTY_STRING_ARRAY)
        hashMap.put([self.CUSTOMIZER_NAME], ONE_EMPTY_STRING_ARRAY)
        hashMap.put([self.BODY_VIEWNAMEKEY], ONE_EMPTY_STRING_ARRAY)
        hashMap.put([self.TITLE_VIEWNAMEKEY], ONE_EMPTY_STRING_ARRAY)
        hashMap.put([self.GLOBALS_NEW], ONE_EMPTY_STRING_ARRAY)
        hashMap.put([self.GLOBALS_INSERT], ONE_EMPTY_STRING_ARRAY)
        hashMap.put([self.GLOBALS_DELETE], ONE_EMPTY_STRING_ARRAY)
        hashMap.put([self.GLOBALS_EDIT], ONE_EMPTY_STRING_ARRAY)
        hashMap.put([self.GLOBALS_UPDATE], ONE_EMPTY_STRING_ARRAY)
        replace = None
        rootViewName = replace.all(viewName)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            self.logUtil.putF("RootViewName for ObjectConfig: " + (rootViewName if rootViewName is not None else "null"), self, "getPageNameHack")
        return rootViewName
# from java.util.HashMap import HashMap
# from org.allbinary.globals.GLOBALS2 import GLOBALS2
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.string.regex.replace.Replace import Replace
# from org.allbinary.logic.visual.transform.info.CustomizerTransformInfoData import CustomizerTransformInfoData
# from org.allbinary.logic.visual.transform.template.customizer.bodies.BodyData import BodyData
# from org.allbinary.logic.visual.transform.template.customizer.widgets.title.TitleData import TitleData
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


def _TransformTemplateCustomizerUtil_instance():
    return TransformTemplateCustomizerUtil()

lazy_static(TransformTemplateCustomizerUtil, "instance", _TransformTemplateCustomizerUtil_instance)

