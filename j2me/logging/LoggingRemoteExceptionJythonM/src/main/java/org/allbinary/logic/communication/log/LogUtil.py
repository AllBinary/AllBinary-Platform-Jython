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
# package org.allbinary.logic.communication.log

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.System import System
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import traceback
from ab.java.lang.JavaRuntimeStatic import lazy_static


#ActualPlatform
class LogUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        self.MESSAGE = "message"
        self.isFirstException = True
        self.timeDelayHelper = TimeDelayHelper(200000)
        if "abeClientInformation" not in vars(self): self.abeClientInformation = None
        self.stringBuffer = StringMaker()
    

    @staticmethod
    def getInstance():
        return LogUtil.instance
    

    def __init__(self):
        LogUtil._init_fields(self)
    

    @java_hints(log="Log")
    def putL(self, log):
        if log is None:
            return
        specialMessage = log.getSpecialMessage()
        anyType = log.getObject()
        functionName = log.getFunctionName()
        exception = log.getThrowable()
        self.put(specialMessage, anyType, functionName, exception)
    

    @java_hints(specialMessage="str", anyType="object", functionName="str")
    def putF(self, specialMessage, anyType, functionName):
        pass
    

    @java_hints(specialMessage="str", className="str", functionName="str")
    def putFS(self, specialMessage, className, functionName):
        pass
    

    @java_hints(specialMessage="str", anyType="object", functionName="str", exception="object")
    def put(self, specialMessage, anyType, functionName, exception):
        from ab.org.allbinary.logic.communication.log.LogFormatUtil import LogFormatUtil
        from ab.org.allbinary.logic.communication.log.XmlRpcRemoteLogClient import XmlRpcRemoteLogClient
        from ab.org.apache.xmlrpc.XmlRpcException import XmlRpcException
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.canvas.SpecialMessageUtil import SpecialMessageUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        if exception is not None:
            if java_compare_to(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(exception)), __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(XmlRpcException)) == 0:
                return
            if java_compare_to(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(exception)), __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(IOException)) == 0:
                return
            if self.isFirstException or java_predicate(self.timeDelayHelper, "isTimeTNT"):
                className = CommonStrings.getInstance().EMPTY
                self.isFirstException = False
                if anyType is not None and __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(anyType)) is not None:
                    className = java_new_string(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(anyType)))
                message = LogFormatUtil.getInstance().get(className, functionName, specialMessage, exception)
                try:
                    print("Eeeek")
                    if self.abeClientInformation is None:
                        raise RuntimeError()
                    hashtable = self.abeClientInformation.toHashtable()
                    self.stringBuffer.delete(0, self.stringBuffer.length())
                    self.stringBuffer.append(message)
                    self.stringBuffer.append(CommonSeps.getInstance().SPACE)
                    self.stringBuffer.append(SpecialMessageUtil.getInstance().get())
                    hashtable.put(self.MESSAGE, unicode(self.stringBuffer))
                    XmlRpcRemoteLogClient(self.abeClientInformation).get(hashtable)
                except BaseException as e:
                    print("Exception")
                    (lambda _jt: traceback.print_exception(type(_jt), _jt, None))(e)
# from java.io.IOException import IOException
# from org.apache.xmlrpc.XmlRpcException import XmlRpcException
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.canvas.SpecialMessageUtil import SpecialMessageUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.time.TimeDelayHelper import TimeDelayHelper
# from org.allbinary.util.ABHashtable import ABHashtable


def _LogUtil_instance():
    return LogUtil()

lazy_static(LogUtil, "instance", _LogUtil_instance)

