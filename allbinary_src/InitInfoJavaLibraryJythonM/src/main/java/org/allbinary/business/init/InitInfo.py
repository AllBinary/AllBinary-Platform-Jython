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
# package org.allbinary.business.init

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static


class InitInfo(object):
    instance = None
    _lock = threading.RLock()

    def _init_fields(self):
        self.TESTING = "TESTING"
        self.MAINPATH = "MAINPATH"
        self.TESTHTMLPATH = "TESTHTMLPATH"
        self.testing = None
        self.mainPath = None
        self.testHtmlPath = None
        self.hasRead = False
    

    @staticmethod
    def getInstance():
        return InitInfo.instance
    

    def __init__(self):
        InitInfo._init_fields(self)
    

    # throws InitException
    def set_j0(self):
        with self._lock:
            return InitInfo.__dict__["_set_j0_unlocked"].__get__(self, InitInfo)()

    def _set_j0_unlocked(self):
        from ab.org.allbinary.business.init.InitInfoEntity import InitInfoEntity
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            initInfoEntity = InitInfoEntity()
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PRELOADER):
                PreLogUtil.put("created entity", "InitInfo", "set()")
            if not (initInfoEntity.is_()):
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PRELOADER):
                    PreLogUtil.put("adding", "InitInfo", "set()")
                initInfoEntity.add()
            else:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PRELOADER):
                    PreLogUtil.put("update", "InitInfo", "set()")
                initInfoEntity.update()
            self.hasRead = False
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PRELOADERERROR):
                PreLogUtil.putOE("error", "InitInfo", "set()", e)
    

    @java_hints(hashMap="HashMap")
    def set_j1(self, hashMap):
        with self._lock:
            return InitInfo.__dict__["_set_j1_unlocked"].__get__(self, InitInfo)(hashMap)

    @java_hints(hashMap="HashMap")
    def _set_j1_unlocked(self, hashMap):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        try:
            self.testing = hashMap.get(self.TESTING)
            self.mainPath = AbPath(hashMap.get(self.MAINPATH), StringUtil.getInstance().EMPTY_STRING)
            self.testHtmlPath = AbPath(hashMap.get(self.TESTHTMLPATH), StringUtil.getInstance().EMPTY_STRING)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PRELOADERERROR):
                PreLogUtil.putOE("error", "InitInfo", "set()", e)

    def set(self, *args):
        implementation = InitInfo.__dict__.get("set_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, InitInfo)(*args)
        return super(InitInfo, self).set(*args)
    

    def get(self):
        with self._lock:
            return InitInfo.__dict__["_get_unlocked"].__get__(self, InitInfo)()

    def _get_unlocked(self):
        from ab.org.allbinary.business.init.InitInfoEntity import InitInfoEntity
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            self.testing = None
            self.mainPath = None
            self.testHtmlPath = None
            initInfoEntity = InitInfoEntity()
            initInfoEntity.get()
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PRELOADERERROR):
                PreLogUtil.putOE("error", "InitInfo", "set()", e)
            return
    

    @java_hints(value="bool")
    def setHasRead(self, value):
        with self._lock:
            return InitInfo.__dict__["_setHasRead_unlocked"].__get__(self, InitInfo)(value)

    @java_hints(value="bool")
    def _setHasRead_unlocked(self, value):
        self.hasRead = value
    

    def updateIfNeeded(self):
        with self._lock:
            return InitInfo.__dict__["_updateIfNeeded_unlocked"].__get__(self, InitInfo)()

    def _updateIfNeeded_unlocked(self):
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            if not (self.hasRead):
                self.hasRead = True
                self.get()
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PRELOADERERROR):
                PreLogUtil.putOE("error", "InitInfo", "updateIfNeeded()", e)
            return
    

    def isTesting(self):
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        from ab.org.allbinary.logic.java.bool.BooleanUtil import BooleanUtil
        try:
            self.updateIfNeeded()
            return BooleanUtil.getInstance().getFromString(self.testing)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PRELOADERERROR):
                PreLogUtil.putOE("error", "InitInfo", "updateIfNeeded()", e)
            return False
    

    def getTesting(self):
        self.updateIfNeeded()
        return self.testing
    

    def getTestHtmlPath(self):
        self.updateIfNeeded()
        if self.testHtmlPath is not None:
            return unicode(self.testHtmlPath)
        else:
            return None
    

    def getMainPath(self):
        self.updateIfNeeded()
        if self.mainPath is not None:
            return unicode(self.mainPath)
        else:
            return None
    

    @java_hints(value="str")
    def setTesting(self, value):
        self.testing = value
    

    @java_hints(value="AbPath")
    def setTestHtmlPath(self, value):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        self.testHtmlPath = value
    

    @java_hints(value="AbPath")
    def setMainPath(self, value):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        self.mainPath = value
    

    @java_hints(abPath="AbPath")
    def isMainPathValid(self, abPath):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        return True
    

    @java_hints(abPath="AbPath")
    def isTestHtmlPathValid(self, abPath):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        return True
    

    # throws Exception
    @java_hints(testing="str")
    def isTestingValid(self, testing):
        from ab.org.allbinary.logic.java.bool.BooleanUtil import BooleanUtil
        return BooleanUtil.getInstance().isStringBoolean(testing)
    

    def toHashMap(self):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.StdUtil import StdUtil
        hashMap = StdUtil.getInstance().createHashMap()
        hashMap.put(self.TESTING, self.getTesting())
        hashMap.put(self.MAINPATH, self.getMainPath())
        hashMap.put(self.TESTHTMLPATH, self.getTestHtmlPath())
        return hashMap
# from java.util.HashMap import HashMap
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.allbinary.logic.java.bool.BooleanUtil import BooleanUtil
# from org.allbinary.logic.string.StringUtil import StringUtil


def _InitInfo_instance():
    return InitInfo()

lazy_static(InitInfo, "instance", _InitInfo_instance)

