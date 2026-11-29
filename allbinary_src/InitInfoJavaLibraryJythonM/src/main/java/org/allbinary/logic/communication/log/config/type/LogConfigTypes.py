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

import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static


class LogConfigTypes(object):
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
        with LogConfigTypes._lock:
            return LogConfigTypes._init_unlocked()

    @staticmethod
    def _init_unlocked():
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.communication.log.config.LoggingInitInfo import LoggingInitInfo
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        try:
            PreLogUtil.put("Initialize LogconfigTypes", "LogConfigTypes", "init()")
            LogConfigTypeFactory.getInstance()
            loggingInitInfo = LoggingInitInfo()
            logConfigTypeVector = loggingInitInfo.getTypeList()
            PreLogUtil.put("Number Of Log Configs: " + unicode(loggingInitInfo.getNumberOfLogConfigs()), "LogConfigTypes", "init()")
            PreLogUtil.put("Number Of Log Config Type Names: " + unicode(logConfigTypeVector.size()), "LogConfigTypes", "init()")
            LogConfigTypes.LOGGING.addAllList(logConfigTypeVector)
            LogConfigTypes.LOGGING.add(LogConfigTypeFactory.getInstance().NETBEANS_MODULE)
        except Exception as e:
            PreLogUtil.putSE("Unable to initialize LogConfigTypes", "LogConfigTypes", "init()", e)
    

    # throws Exception
    @staticmethod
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
            if logConfigType.getName().compareTo(name) == 0:
                return logConfigType
        raise Exception("No Such LogConfigType: " + name)
# from org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
# from org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.logic.communication.log.config.LoggingInitInfo import LoggingInitInfo
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.w3c.dom.Node import Node


def _LogConfigTypes_LOGGING():
    from ab.org.allbinary.util.BasicArrayList import BasicArrayList
    from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
    return BasicArrayListD()

lazy_static(LogConfigTypes, "LOGGING", _LogConfigTypes_LOGGING)

LogConfigTypes._static_init()

