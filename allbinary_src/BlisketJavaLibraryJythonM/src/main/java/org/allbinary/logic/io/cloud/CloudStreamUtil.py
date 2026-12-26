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
# package org.allbinary.logic.io

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class CloudStreamUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()

    def __init__(self):
        CloudStreamUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return CloudStreamUtil.instance
    

    # throws Exception
    @java_hints(file="AbFile")
    def getFile(self, file):
        from ab.java.io.InputStream import InputStream
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        inputStream = AbFileInputStream.createFromAbFile(file)
        available = inputStream.available()
        if available > 0:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                self.logUtil.putF("Cloud File Bytes: " + unicode(available), self, "processRequest()")
        return inputStream
    

    # throws Exception
    @java_hints(file="AbFile")
    def getFileAnyWhere(self, file):
        from ab.java.io.InputStream import InputStream
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        inputStream = AbFileLocalInputStream(file)
        available = inputStream.available()
        if available > 0:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                self.logUtil.putF("Local File Bytes: " + unicode(available), self, "processRequest()")
        else:
            inputStream = AbFileInputStream.createFromAbFile(file)
            available = inputStream.available()
            if available > 0:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEWERROR):
                    self.logUtil.putF("Cloud File Bytes: " + unicode(available), self, "processRequest()")
        return inputStream
    

    # throws Exception
    @java_hints(file="AbFile")
    def getFileLocal(self, file):
        from ab.java.io.InputStream import InputStream
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        inputStream = AbFileLocalInputStream(file)
        available = inputStream.available()
        if available > 0:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                self.logUtil.putF("Local File Bytes: " + unicode(available), self, "processRequest()")
        return inputStream
# from java.io.InputStream import InputStream
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


def _CloudStreamUtil_instance():
    return CloudStreamUtil()

lazy_static(CloudStreamUtil, "instance", _CloudStreamUtil_instance)

