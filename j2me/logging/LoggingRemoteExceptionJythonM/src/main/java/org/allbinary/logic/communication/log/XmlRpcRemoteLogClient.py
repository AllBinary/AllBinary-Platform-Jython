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

from ab.java.lang.System import System
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.logic.communication.xmlrpc.XmlRpcAbeClient import XmlRpcAbeClient


@java_inherited_overloads
class XmlRpcRemoteLogClient(XmlRpcAbeClient):
    def _java_defaults(self):
        vars(self).setdefault("noCrypt", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.system.security.crypt.jcehelper.NoCrypt import NoCrypt
        self.noCrypt = NoCrypt()
    

    def __init__(self, clientInfo):
        XmlRpcRemoteLogClient._java_defaults(self)
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        super(XmlRpcRemoteLogClient, self).__init__(clientInfo, "SSLLogServ.logUtil")
        XmlRpcRemoteLogClient._init_fields(self)
    

    # throws Exception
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
            serverUrl = serverUrl[0:index + 1] + "logservssl.php"
            xmlRpcClient = XmlRpcClient(serverUrl)
            self.setClient(xmlRpcClient)
            xmlRpcClient.setBasicAuthentication(StringUtil.getInstance().EMPTY_STRING, StringUtil.getInstance().EMPTY_STRING)
            hashtable = anyType
            param.add(hashtable)
            result = xmlRpcClient.executeWithCrypt(self.getRemoteMethod(), param, self.noCrypt)
            print(unicode(CommonLabels.getInstance().RESULT_ + CommonSeps.getInstance().NEW_LINE) + unicode(result))
            return result
        except OSError as e:
            print("IOException Trying Other Servers")
            if not (unicode(e).startsWith(self.HOST_NOT_RESOLVED)):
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


