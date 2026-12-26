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
# package org.allbinary.logic.communication.log.config.type

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_static_block
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static


class LogConfigTypes(object):
    CLASS_LOCK_OBJECT = None
    JSP_ERROR_NO_FUNCTION = "in JSP Not In Function"
    LOGGING = None
    _lock = threading.RLock()
    

    @staticmethod
    def _static_init():
        LogConfigTypes.init()
    

    def __init__(self):
        pass
    

    @staticmethod
    def init():
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.communication.log.config.LoggingInitInfo import LoggingInitInfo
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        with java_monitor(LogConfigTypes.CLASS_LOCK_OBJECT):
            try:
                PreLogUtil.put("Initialize LogconfigTypes", "LogConfigTypes", "init()")
                LogConfigTypeFactory.getInstance()
                loggingInitInfo = LoggingInitInfo()
                logConfigTypeVector = loggingInitInfo.getTypeList()
                PreLogUtil.put("Number Of Log Configs: " + java_str(loggingInitInfo.getNumberOfLogConfigs()), "LogConfigTypes", "init()")
                PreLogUtil.put("Number Of Log Config Type Names: " + unicode(logConfigTypeVector.size()), "LogConfigTypes", "init()")
                LogConfigTypes.LOGGING.addAllList(logConfigTypeVector)
                LogConfigTypes.LOGGING.add(LogConfigTypeFactory.getInstance().NETBEANS_MODULE)
            except Exception as e:
                PreLogUtil.putSE("Unable to initialize LogConfigTypes", "LogConfigTypes", "init()", e)
    

    # throws Exception
    @staticmethod
    @java_hints(node="Node")
    def getInstance(node):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeData import LogConfigTypeData
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeData import LogConfigTypeData
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigType import LogConfigType
        from ab.org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.w3c.dom.Node import Node
        nameValueNode = DomSearchHelper.getNode(LogConfigTypeData.getInstance().NAME, node.getChildNodes())
        name = DomNodeHelper.getTextNodeValue(nameValueNode)
        descriptionValueNode = DomSearchHelper.getNodeNoThrow(LogConfigTypeData.getInstance().DESCRIPTION, node.getChildNodes())
        if descriptionValueNode is not None:
            description = DomNodeHelper.getTextNodeValue(descriptionValueNode)
        availableLogConfigTypes = LogConfigType.availableLogConfigTypes
        size = availableLogConfigTypes.size()
        logConfigType = None
        for index in range(0, size):
            logConfigType = availableLogConfigTypes.get(index)
            if java_compare_to(logConfigType.getName(), name) == 0:
                return logConfigType
        raise Exception("No Such LogConfigType: " + (name if name is not None else "null"))
# from org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
# from org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.logic.communication.log.config.LoggingInitInfo import LoggingInitInfo
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.w3c.dom.Node import Node


def _LogConfigTypes_CLASS_LOCK_OBJECT():
    return object()

lazy_static(LogConfigTypes, "CLASS_LOCK_OBJECT", _LogConfigTypes_CLASS_LOCK_OBJECT)

def _LogConfigTypes_LOGGING():
    from ab.org.allbinary.util.BasicArrayList import BasicArrayList
    from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
    return BasicArrayListD()

lazy_static(LogConfigTypes, "LOGGING", _LogConfigTypes_LOGGING)

java_static_block(LogConfigTypes)

