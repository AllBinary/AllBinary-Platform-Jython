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


#Android
class ResourceUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.NullUtil import NullUtil
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.context = NullUtil.getInstance().NULL_OBJECT
        self.resources = NullUtil.getInstance().NULL_OBJECT
        self.hashMap = StdUtil.getInstance().createHashtable()
    

    @staticmethod
    def getInstance():
        return ResourceUtil.instance
    

    def __init__(self):
        ResourceUtil._init_fields(self)
    

    def setLoadingPaths(self, path, ext):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil.putF(CommonStrings.getInstance().NOT_IMPLEMENTED, self, "setLoadingPaths")
    

    def getContext(self):
        from ab.android.content.Context import Context
        return self.context
    

    def setContextFromActivity(self, activity):
        from ab.android.app.Activity import Activity
        self.context = activity
    

    def setContext(self, aContext):
        from ab.android.content.Context import Context
        self.context = aContext
    

    def getResourceId(self, resource):
        from ab.org.allbinary.debug.DebugFactory import DebugFactory
        from ab.org.allbinary.debug.NoDebug import NoDebug
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        value = self.hashMap.get(resource)
        if DebugFactory.getInstance() != NoDebug.getInstance():
            PreLogUtil.put(unicode(StringMaker().append(resource).append(CommonSeps.getInstance().COLON).append(unicode(value))), self, "getResourceId")
        return value
    

    def addResource(self, resource, value):
        from ab.org.allbinary.debug.DebugFactory import DebugFactory
        from ab.org.allbinary.debug.NoDebug import NoDebug
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        if DebugFactory.getInstance() != NoDebug.getInstance():
            PreLogUtil.put(unicode(StringMaker().append(resource).append(CommonSeps.getInstance().COLON).append(unicode(value))), self, "addResource")
            if self.containsDuplicate(resource, value):
                ForcedLogUtil.log(unicode(StringMaker().append("Found Duplicate Resource: ").append(resource)), self)
        self.hashMap.put(resource, value)
    

    def containsDuplicate(self, resource, value):
        from ab.org.allbinary.util.HashtableUtil import HashtableUtil
        objectArray = HashtableUtil.getInstance().getKeysAsArray(self.hashMap)
        index = len(objectArray)
        while True:
            index = index - 1
            if not (index >= 0): break
            integer = self.hashMap.get(objectArray[index])
            if resource != objectArray[index]:
                if value != integer:
                    if int(value) == int(integer):
                        return True
        return False
    

    def setResources(self, resources):
        from ab.android.content.res.Resources import Resources
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.logUtil.putF(unicode(StringMaker().append("Resource Loader: ").append(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(resources)))), self, "setResources")
        self.resources = resources
    

    # throws Exception
    def getResourceAsStream(self, resource):
        from ab.java.io.InputStream import InputStream
        from ab.android.content.res.Resources import Resources
        integer = self.hashMap.get(resource)
        id = int(integer)
        resources = (self.resources)
        inputStream = resources.openRawResource(id)
        if inputStream is not None:
            return inputStream
        return inputStream
# from java.io.InputStream import InputStream
# from android.app.Activity import Activity
# from android.content.Context import Context
# from android.content.res.Resources import Resources
# from org.allbinary.debug.DebugFactory import DebugFactory
# from org.allbinary.debug.NoDebug import NoDebug
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.ABHashtable import ABHashtable
# from org.allbinary.util.HashtableUtil import HashtableUtil


def _ResourceUtil_instance():
    return ResourceUtil()

lazy_static(ResourceUtil, "instance", _ResourceUtil_instance)

