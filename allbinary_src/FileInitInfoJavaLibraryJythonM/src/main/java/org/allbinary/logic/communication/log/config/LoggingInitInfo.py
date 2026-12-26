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
# package org.allbinary.logic.communication.log.config

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static


class LoggingInitInfo(object):
    INITFILENAME = "logConfig.xml"
    PACKAGE = None
    logConfigInfoList = None
    hasRead = False
    _lock = threading.RLock()
    

    def __init__(self):
        pass
    

    # throws Exception
    @staticmethod
    def getDoc():
        with LoggingInitInfo._lock:
            return LoggingInitInfo._getDoc_unlocked()

    @staticmethod
    def _getDoc_unlocked():
        from ab.org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.logic.io.AbFileLocalInputStream import AbFileLocalInputStream
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.w3c.dom.Document import Document
        path = (_js if [_js for _js in (URLGLOBALS.getWebappPath(),)][0] is not None else "null") + (LoggingInitInfo.PACKAGE if LoggingInitInfo.PACKAGE is not None else "null")
        FILEABPATH = AbPath(path, LoggingInitInfo.INITFILENAME)
        file = AbFile.createAbFileFromAbPath(FILEABPATH)
        document = getattr(DomDocumentHelper, "create_j1_1", DomDocumentHelper.create)(AbFileLocalInputStream(file))
        return document
    

    # throws Exception
    @staticmethod
    def write():
        with LoggingInitInfo._lock:
            return LoggingInitInfo._write_unlocked()

    @staticmethod
    def _write_unlocked():
        try:
            LoggingInitInfo.hasRead = False
        except Exception as e:
            raise e
    

    # throws Exception
    @staticmethod
    def read():
        with LoggingInitInfo._lock:
            return LoggingInitInfo._read_unlocked()

    @staticmethod
    def _read_unlocked():
        from ab.org.allbinary.logic.communication.log.config.LogConfigsData import LogConfigsData
        from ab.org.allbinary.logic.communication.log.config.LogConfigData import LogConfigData
        from ab.org.allbinary.logic.communication.log.config.LogConfig import LogConfig
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        try:
            document = LoggingInitInfo.getDoc()
            logConfigsNodeList = document.getElementsByTagName(LogConfigsData.getInstance().NAME)
            logConfigsNode = logConfigsNodeList.item(0)
            logConfigNodeVector = DomSearchHelper.getAllNodes(LogConfigData.getInstance().NAME, logConfigsNode.getChildNodes())
            LoggingInitInfo.logConfigInfoList = BasicArrayListD()
            size = logConfigNodeVector.size()
            for i in range(0, size):
                node = logConfigNodeVector.get(i)
                logConfigInfo = LogConfig(node)
                LoggingInitInfo.logConfigInfoList.add(logConfigInfo)
        except Exception as e:
            raise e
    

    @staticmethod
    @java_hints(value="bool")
    def setHasRead(value):
        with LoggingInitInfo._lock:
            return LoggingInitInfo._setHasRead_unlocked(value)

    @staticmethod
    @java_hints(value="bool")
    def _setHasRead_unlocked(value):
        LoggingInitInfo.hasRead = value
    

    # throws Exception
    @staticmethod
    def updateIfNeeded():
        with LoggingInitInfo._lock:
            return LoggingInitInfo._updateIfNeeded_unlocked()

    @staticmethod
    def _updateIfNeeded_unlocked():
        if not (LoggingInitInfo.hasRead):
            LoggingInitInfo.read()
            LoggingInitInfo.hasRead = True
            if LoggingInitInfo.logConfigInfoList is None:
                raise Exception("Read Failed")
    

    def isValid(self):
        try:
            return True
        except Exception as e:
            return False
    

    @staticmethod
    @java_hints(logConfigInfoVector="BasicArrayList")
    def set(logConfigInfoVector):
        with LoggingInitInfo._lock:
            return LoggingInitInfo._set_unlocked(logConfigInfoVector)

    @staticmethod
    @java_hints(logConfigInfoVector="BasicArrayList")
    def _set_unlocked(logConfigInfoVector):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        LoggingInitInfo.logConfigInfoList = logConfigInfoVector
    

    # throws Exception
    @staticmethod
    def get():
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        LoggingInitInfo.updateIfNeeded()
        return LoggingInitInfo.logConfigInfoList
    

    # throws Exception
    @staticmethod
    def getTypeNameList():
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        LoggingInitInfo.updateIfNeeded()
        allLogTypeVector = BasicArrayListD()
        size = LoggingInitInfo.logConfigInfoList.size()
        for index in range(0, size):
            logConfigInfo = LoggingInitInfo.logConfigInfoList.objectArray[index]
            logTypeVector = logConfigInfo.getTypeVector()
            if java_predicate(logConfigInfo, "isEnabled"):
                allLogTypeVector.addAllList(logTypeVector)
        return allLogTypeVector
    

    # throws Exception
    @staticmethod
    def getTypeList():
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        LoggingInitInfo.updateIfNeeded()
        allLogTypeVector = BasicArrayListD()
        size = LoggingInitInfo.logConfigInfoList.size()
        for index in range(0, size):
            logConfigInfo = LoggingInitInfo.logConfigInfoList.objectArray[index]
            logTypeVector = logConfigInfo.getTypeVector()
            if java_predicate(logConfigInfo, "isEnabled"):
                allLogTypeVector.addAllList(logTypeVector)
        return allLogTypeVector
    

    # throws Exception
    def getNumberOfLogConfigs(self):
        return LoggingInitInfo.logConfigInfoList.size()
    

    def toString(self):
        from ab.org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
        from ab.org.w3c.dom.Document import Document
        try:
            document = LoggingInitInfo.getDoc()
            return XmlDocumentHelper.toString(document)
        except Exception as e:
            return "Error"

    def __str__(self):
        return self.toString()
# from org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
# from org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
# from org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
# from org.allbinary.globals.PATH_GLOBALS import PATH_GLOBALS
# from org.allbinary.globals.URLGLOBALS import URLGLOBALS
# from org.allbinary.logic.io.AbFileLocalInputStream import AbFileLocalInputStream
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.w3c.dom.NodeList import NodeList


def _LoggingInitInfo_PACKAGE():
    from ab.org.allbinary.globals.PATH_GLOBALS import PATH_GLOBALS
    return PATH_GLOBALS.getInstance().INIT_PATH

lazy_static(LoggingInitInfo, "PACKAGE", _LoggingInitInfo_PACKAGE)

