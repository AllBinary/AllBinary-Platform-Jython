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



class NameSpaceRequestParam(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "nameSpaceVector" not in vars(self): self.nameSpaceVector = None
        if "nameSpacePropertiesHashMap" not in vars(self): self.nameSpacePropertiesHashMap = None
        if "value" not in vars(self): self.value = None
    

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
        packages = nameSpace[beginIndex + __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_length"]).java_length(NameSpaceRequestParamData.NAME) + __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_length"]).java_length(NameSpaceRequestParamData.SEP):]
        sepTokenizer = Tokenizer(NameSpaceRequestParamData.SEP)
        nameSpaceWithPropertiesVector = sepTokenizer.getTokensFromString(packages, BasicArrayListD())
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
            self.logUtil.putF("\nSep Tokens: " + unicode(nameSpaceWithPropertiesVector), self, "NameSpaceRequestParam()")
        nameSpaceAndPropertiesTokenizer = Tokenizer(NameSpaceRequestParamData.PROPERTIES)
        packageIndex = 0
        list_ = BasicArrayListD()
        index = 0
        size = nameSpaceWithPropertiesVector.size()
        while index < size:
            index = index + 1
            nameSpaceWithProperties = nameSpaceWithPropertiesVector.get((index - 1))
            list_.clear()
            nameSpaceAndPropertiesVector = nameSpaceAndPropertiesTokenizer.getTokensFromString(nameSpaceWithProperties, list_)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
                self.logUtil.putF("\nPackageName and PackageName Properties Tokens: " + unicode(nameSpaceAndPropertiesVector), self, "NameSpaceRequestParam()")
            if nameSpaceAndPropertiesVector.size() > 0:
                packageName = nameSpaceAndPropertiesVector.get(0)
                if packageName is None:
                    raise Exception("Package Name Is Null")
                self.nameSpaceVector.add(packageName)
                if nameSpaceAndPropertiesVector.size() > 1:
                    properties = nameSpaceAndPropertiesVector.get(1)
                    packagePropertiesHashMap = self.generatePackagePropertiesHashMap(properties)
                    self.nameSpacePropertiesHashMap.put(unicode(packageIndex), packagePropertiesHashMap)
                packageIndex += 1
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
            self.logUtil.putF("NameSpace: " + unicode(self.nameSpaceVector), self, "NameSpaceRequestParam()")
    

    def getPackages(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
            self.logUtil.putF("NameSpace: " + unicode(self.nameSpaceVector), self, "getPackages()")
        return self.nameSpaceVector
    

    def getPackageProperties(self, packageIndex):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        packagePropertiesHashMap = self.nameSpacePropertiesHashMap.get(unicode(packageIndex))
        if packagePropertiesHashMap is None:
            packagePropertiesHashMap = StdUtil.getInstance().createHashMap()
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
            self.logUtil.putF("Package Properties: " + unicode(packagePropertiesHashMap), self, "getPackagesProperties()")
        return packagePropertiesHashMap
    

    def getValue(self):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
            self.logUtil.putF("\nValue: " + self.value, self, "getValue()")
        return self.value
    

    # throws Exception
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
                index2 = index2 + 1
                propertyName = propertyNameValueVector.get((index2 - 1))
                if propertyNameValueVector.size() > 1:
                    index2 = index2 + 1
                    propertyValue = propertyNameValueVector.get((index2 - 1))
                    if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
                        self.logUtil.putF("\nProperty Name: " + propertyName + "\nProperty Value: " + propertyValue, self, "generatePackagePropertiesHashMap()")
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


