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
# package org.allbinary.data.resource

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


#J2ME
class ResourceUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    @staticmethod
    def getInstance():
        return ResourceUtil.instance
    

    def __init__(self):
        ResourceUtil._init_fields(self)
    

    def setLoadingPaths(self, path, ext):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil.putF(CommonStrings.getInstance().NOT_IMPLEMENTED, self, "setLoadingPaths")
    

    # throws Exception
    def getResourceAsStream(self, resource):
        from ab.java.io.InputStream import InputStream
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        inputStream = __import__("ab.java.lang.ClassLoader", fromlist=["ClassLoader"]).ClassLoader.classResource(type(resource), resource, True)
        if inputStream is None:
            inputStream = self.getResourceAsStreamAtStart(resource, 2)
            if inputStream is None:
                inputStream = self.getResourceAsStreamAtStart(resource, 1)
                if inputStream is None:
                    stringMaker = StringMaker()
                    index = resource.rfind('/')
                    resourcePath = resource[index + 1:]
                    inputStream = __import__("ab.java.lang.ClassLoader", fromlist=["ClassLoader"]).ClassLoader.classResource(type(resource), resourcePath, True)
                    if inputStream is None:
                        resourcePath = resource[index:]
                        inputStream = __import__("ab.java.lang.ClassLoader", fromlist=["ClassLoader"]).ClassLoader.classResource(type(resource), resourcePath, True)
                        if inputStream is None:
                            RES = "res"
                            resourcePath = unicode(stringMaker.append(RES).append(resource[index:]))
                            inputStream = __import__("ab.java.lang.ClassLoader", fromlist=["ClassLoader"]).ClassLoader.classResource(type(resource), resourcePath, True)
                            if inputStream is None:
                                stringMaker.delete(0, stringMaker.length())
                                resourcePath = unicode(stringMaker.append("/").append(RES).append(resource[index:]))
                                inputStream = __import__("ab.java.lang.ClassLoader", fromlist=["ClassLoader"]).ClassLoader.classResource(type(resource), resourcePath, True)
                                COLON = CommonSeps.getInstance().COLON
                                if inputStream is None:
                                    stringMaker.delete(0, stringMaker.length())
                                    resourcePath = unicode(stringMaker.append(RES).append(COLON).append(resource[index:]))
                                    inputStream = __import__("ab.java.lang.ClassLoader", fromlist=["ClassLoader"]).ClassLoader.classResource(type(resource), resourcePath, True)
                                    if inputStream is None:
                                        stringMaker.delete(0, stringMaker.length())
                                        resourcePath = unicode(stringMaker.append(RES).append(COLON).append(resource[index + 1:]))
                                        inputStream = __import__("ab.java.lang.ClassLoader", fromlist=["ClassLoader"]).ClassLoader.classResource(type(resource), resourcePath, True)
                                        if inputStream is None:
                                            RESOURCE_STRING = "resource"
                                            stringMaker.delete(0, stringMaker.length())
                                            resourcePath = unicode(stringMaker.append(RESOURCE_STRING).append(COLON).append(resource[index:]))
                                            inputStream = __import__("ab.java.lang.ClassLoader", fromlist=["ClassLoader"]).ClassLoader.classResource(type(resource), resourcePath, True)
                                            if inputStream is None:
                                                stringMaker.delete(0, stringMaker.length())
                                                resourcePath = unicode(stringMaker.append(RESOURCE_STRING).append(COLON).append(resource[index + 1:]))
                                                inputStream = __import__("ab.java.lang.ClassLoader", fromlist=["ClassLoader"]).ClassLoader.classResource(type(resource), resourcePath, True)
                                                if inputStream is None:
                                                    stringMaker.delete(0, stringMaker.length())
                                                    raise Exception(unicode(stringMaker.append("Unable to obtain: ").append(resource)))
        return inputStream
    

    # throws Exception
    def getResourceAsStreamAtStart(self, resource, startIndex):
        from ab.java.io.InputStream import InputStream
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        stringMaker = StringMaker()
        index = resource.find(CommonSeps.getInstance().COLON)
        resourcePath = resource[index + startIndex:]
        inputStream = __import__("ab.java.lang.ClassLoader", fromlist=["ClassLoader"]).ClassLoader.classResource(type(resource), resourcePath, True)
        if inputStream is not None:
            return inputStream
        return inputStream
    

    def addResource(self, resource, value):
        pass
# from java.io.InputStream import InputStream
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings


def _ResourceUtil_instance():
    return ResourceUtil()

lazy_static(ResourceUtil, "instance", _ResourceUtil_instance)

