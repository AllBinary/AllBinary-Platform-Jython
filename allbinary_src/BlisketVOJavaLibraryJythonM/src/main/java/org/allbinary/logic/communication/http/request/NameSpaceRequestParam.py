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
# package org.allbinary.logic.communication.http.request

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int


class NameSpaceRequestParam(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "nameSpaceVector" not in vars(self): self.nameSpaceVector = None
        if "nameSpacePropertiesHashMap" not in vars(self): self.nameSpacePropertiesHashMap = None
        if "value" not in vars(self): self.value = None
    

    @java_hints(nameSpace="str", value="str")
    def __init__(self, nameSpace, value):
        from ab.org.allbinary.logic.communication.http.request.NameSpaceRequestParamData import NameSpaceRequestParamData
        from ab.org.allbinary.logic.communication.http.request.NameSpaceRequestParamData import NameSpaceRequestParamData
        from ab.org.allbinary.logic.communication.http.request.NameSpaceRequestParamData import NameSpaceRequestParamData
        from ab.org.allbinary.logic.communication.http.request.NameSpaceRequestParamData import NameSpaceRequestParamData
        from ab.org.allbinary.logic.communication.http.request.NameSpaceRequestParamData import NameSpaceRequestParamData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.string.tokens.Tokenizer import Tokenizer
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        NameSpaceRequestParam._init_fields(self)
        self.nameSpaceVector = BasicArrayListD()
        self.nameSpacePropertiesHashMap = StdUtil.getInstance().createHashMap()
        self.value = value
        beginIndex = nameSpace.find(NameSpaceRequestParamData.NAME)
        if beginIndex < 0:
            raise Exception("Not a NameSpaceRequest")
        packages = java_substring(nameSpace, (_jw if [_jw for _jw in (beginIndex + len(NameSpaceRequestParamData.NAME) + len(NameSpaceRequestParamData.SEP),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        sepTokenizer = Tokenizer(NameSpaceRequestParamData.SEP)
        nameSpaceWithPropertiesVector = sepTokenizer.getTokensFromString(packages, BasicArrayListD())
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
            self.logUtil.putF("\nSep Tokens: " + (_js if [_js for _js in (unicode(nameSpaceWithPropertiesVector),)][0] is not None else "null"), self, "NameSpaceRequestParam()")
        nameSpaceAndPropertiesTokenizer = Tokenizer(NameSpaceRequestParamData.PROPERTIES)
        packageIndex = 0
        list_ = BasicArrayListD()
        index = 0
        size = nameSpaceWithPropertiesVector.size()
        while index < size:
            nameSpaceWithProperties = nameSpaceWithPropertiesVector.get(([index for index in (index + 1,)][0] - 1 if index < 1073741823 else ([index for index in (index + 1,)][0] - 1 if index != 2147483647 else [index for index in (-2147483648,)][0] + 4294967295)))
            list_.clear()
            nameSpaceAndPropertiesVector = nameSpaceAndPropertiesTokenizer.getTokensFromString(nameSpaceWithProperties, list_)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
                self.logUtil.putF("\nPackageName and PackageName Properties Tokens: " + (_js if [_js for _js in (unicode(nameSpaceAndPropertiesVector),)][0] is not None else "null"), self, "NameSpaceRequestParam()")
            if nameSpaceAndPropertiesVector.size() > 0:
                packageName = nameSpaceAndPropertiesVector.get(0)
                if packageName is None:
                    raise Exception("Package Name Is Null")
                self.nameSpaceVector.add(packageName)
                if nameSpaceAndPropertiesVector.size() > 1:
                    properties = nameSpaceAndPropertiesVector.get(1)
                    packagePropertiesHashMap = self.generatePackagePropertiesHashMap(properties)
                    self.nameSpacePropertiesHashMap.put(java_str(packageIndex), packagePropertiesHashMap)
                packageIndex = packageIndex + 1 if packageIndex != 2147483647 else -2147483648
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
            self.logUtil.putF("NameSpace: " + (_js if [_js for _js in (unicode(self.nameSpaceVector),)][0] is not None else "null"), self, "NameSpaceRequestParam()")
    

    def getPackages(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
            self.logUtil.putF("NameSpace: " + (_js if [_js for _js in (unicode(self.nameSpaceVector),)][0] is not None else "null"), self, "getPackages()")
        return self.nameSpaceVector
    

    @java_hints(packageIndex="int")
    def getPackageProperties(self, packageIndex):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        packagePropertiesHashMap = self.nameSpacePropertiesHashMap.get(java_str(packageIndex))
        if packagePropertiesHashMap is None:
            packagePropertiesHashMap = StdUtil.getInstance().createHashMap()
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
            self.logUtil.putF("Package Properties: " + (_js if [_js for _js in (unicode(packagePropertiesHashMap),)][0] is not None else "null"), self, "getPackagesProperties()")
        return packagePropertiesHashMap
    

    def getValue(self):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
            self.logUtil.putF("\nValue: " + (self.value if self.value is not None else "null"), self, "getValue()")
        return self.value
    

    # throws Exception
    @java_hints(properties="str")
    def generatePackagePropertiesHashMap(self, properties):
        from ab.org.allbinary.logic.communication.http.request.NameSpaceRequestParamData import NameSpaceRequestParamData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.string.tokens.Tokenizer import Tokenizer
        from ab.org.allbinary.logic.visual.dhtml.html.name.HtmlNameMathData import HtmlNameMathData
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        propertiesTokenizer = Tokenizer(NameSpaceRequestParamData.PROPERTIESSEPARATOR)
        packagePropertiesHashMap = StdUtil.getInstance().createHashMap()
        propertyVector = propertiesTokenizer.getTokensFromString(properties, BasicArrayListD())
        list_ = BasicArrayListD()
        propertyTokenizer = Tokenizer(HtmlNameMathData.getInstance().EQUALS)
        index = 0
        size = propertyVector.size()
        while index < size:
            property = propertyVector.get(index)
            list_.clear()
            propertyNameValueVector = propertyTokenizer.getTokensFromString(property, list_)
            index2 = 0
            while index2 < propertyNameValueVector.size():
                propertyName = propertyNameValueVector.get(([index2 for index2 in (index2 + 1,)][0] - 1 if index2 < 1073741823 else ([index2 for index2 in (index2 + 1,)][0] - 1 if index2 != 2147483647 else [index2 for index2 in (-2147483648,)][0] + 4294967295)))
                if propertyNameValueVector.size() > 1:
                    propertyValue = propertyNameValueVector.get(([index2 for index2 in (index2 + 1,)][0] - 1 if index2 < 1073741823 else ([index2 for index2 in (index2 + 1,)][0] - 1 if index2 != 2147483647 else [index2 for index2 in (-2147483648,)][0] + 4294967295)))
                    if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
                        self.logUtil.putF("\nProperty Name: " + (propertyName if propertyName is not None else "null") + "\nProperty Value: " + (propertyValue if propertyValue is not None else "null"), self, "generatePackagePropertiesHashMap()")
                    packagePropertiesHashMap.put(propertyName, propertyValue)
                else:
                    packagePropertiesHashMap.put(propertyName, StringUtil.getInstance().EMPTY_STRING)
        return packagePropertiesHashMap
# from java.util.HashMap import HashMap
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.string.tokens.Tokenizer import Tokenizer
# from org.allbinary.logic.visual.dhtml.html.name.HtmlNameMathData import HtmlNameMathData
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


