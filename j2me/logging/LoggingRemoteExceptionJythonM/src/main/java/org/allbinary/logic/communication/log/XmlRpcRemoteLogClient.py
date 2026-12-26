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
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.org.allbinary.logic.communication.xmlrpc.XmlRpcAbeClient import XmlRpcAbeClient


@java_inherited_overloads
class XmlRpcRemoteLogClient(XmlRpcAbeClient):
    def _java_defaults(self):
        vars(self).setdefault("noCrypt", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.system.security.crypt.jcehelper.NoCrypt import NoCrypt
        self.noCrypt = NoCrypt()
    

    @java_hints(clientInfo="AbeClientInformationInterface")
    def __init__(self, clientInfo):
        XmlRpcRemoteLogClient._java_defaults(self)
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        super(XmlRpcRemoteLogClient, self).__init__(clientInfo, "SSLLogServ.logUtil")
        XmlRpcRemoteLogClient._init_fields(self)
    

    # throws Exception
    @java_hints(anyType="object")
    def get(self, anyType):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.apache.xmlrpc.XmlRpcClient import XmlRpcClient
        from ab.org.apache.xmlrpc.XmlRpcException import XmlRpcException
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        try:
            param = BasicArrayListD()
            serverUrl = self.getClientInfo().getLicenseServer(self.getServer())
            index = serverUrl.rfind("/")
            serverUrl = (_js if [_js for _js in (java_substring(serverUrl, 0, (_jw if [_jw for _jw in (index + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)),)][0] is not None else "null") + "logservssl.php"
            xmlRpcClient = XmlRpcClient(serverUrl)
            self.setClient(xmlRpcClient)
            xmlRpcClient.setBasicAuthentication(StringUtil.getInstance().EMPTY_STRING, StringUtil.getInstance().EMPTY_STRING)
            hashtable = anyType
            param.add(hashtable)
            result = xmlRpcClient.executeWithCrypt(self.getRemoteMethod(), param, self.noCrypt)
            print((_js if [_js for _js in (CommonLabels.getInstance().RESULT_,)][0] is not None else "null") + (_js if [_js for _js in (CommonSeps.getInstance().NEW_LINE,)][0] is not None else "null") + (_js if [_js for _js in (unicode(result),)][0] is not None else "null"))
            return result
        except OSError as e:
            print("IOException Trying Other Servers")
            if not (unicode(e).startswith(self.HOST_NOT_RESOLVED)):
                return self.tryAnother(anyType)
            else:
                raise Exception(self.HOST_NOT_RESOLVED_MSG)
        except XmlRpcException as e:
            return self.tryAnother(anyType)
        except Exception as e:
            return self.tryAnother(anyType)
# from org.allbinary.logic.string.StringUtil import StringUtil
# from java.io.IOException import IOException
# from org.apache.xmlrpc.XmlRpcClient import XmlRpcClient
# from org.apache.xmlrpc.XmlRpcException import XmlRpcException
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.logic.system.security.crypt.jcehelper.NoCrypt import NoCrypt
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.util.ABHashtable import ABHashtable


