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
# package org.allbinary.logic.system.security.licensing.client

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.logic.communication.xmlrpc.XmlRpcAbeClient import XmlRpcAbeClient


@java_inherited_overloads
class XmlRpcAbeLicenseRetrievalClient(XmlRpcAbeClient):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    def __init__(self, clientInfo):
        XmlRpcAbeLicenseRetrievalClient._java_defaults(self)
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        super(XmlRpcAbeLicenseRetrievalClient, self).__init__(clientInfo, "LicServ.getLicense")
        XmlRpcAbeLicenseRetrievalClient._init_fields(self)
    

    # throws Exception
    def get(self, anyType, cryptInterface):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.init.crypt.jcehelper.CryptInterface import CryptInterface
        from ab.org.allbinary.logic.java.exception.ExceptionUtil import ExceptionUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.system.security.licensing.AbeClientLicense import AbeClientLicense
        from ab.org.allbinary.logic.system.security.licensing.AbeLicenseInterface import AbeLicenseInterface
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        from ab.org.apache.xmlrpc.XmlRpcClient import XmlRpcClient
        from ab.org.apache.xmlrpc.XmlRpcException import XmlRpcException
        try:
            server = self.getClientInfo().getLicenseServer(self.getServer())
            stringBuffer = StringMaker()
            stringBuffer.append(self.TRYING)
            stringBuffer.appendint(int(self.getServer()))
            stringBuffer.append(SEP)
            stringBuffer.append(server)
            self.logUtil.putF(unicode(CommonLabels.getInstance().START_LABEL) + unicode(stringBuffer), self, self.commonStrings.GET)
            param = BasicArrayListD()
            xmlRpcClient = XmlRpcClient(server)
            self.setClient(xmlRpcClient)
            xmlRpcClient.setBasicAuthentication(StringUtil.getInstance().EMPTY_STRING, StringUtil.getInstance().EMPTY_STRING)
            hashtable = self.getClientInfo().toHashtable()
            self.logUtil.putF(unicode(self.CLIENT_INFO) + unicode(hashtable), self, self.commonStrings.GET)
            param.add(hashtable)
            result = xmlRpcClient.executeWithCrypt(self.getRemoteMethod(), param, cryptInterface)
            self.logUtil.putF(unicode(self.RESULT) + unicode(result), self, self.commonStrings.GET)
            resultHashtable = result
            if not (AbeClientLicense.hasRequiredKeys(resultHashtable)):
                self.logUtil.putF(self.INVALID, self, self.commonStrings.GET)
                return self.tryAnother(anyType)
            abeLicenseInterface = AbeClientLicense(resultHashtable)
            self.logUtil.putF(unicode(self.commonStrings.END) + unicode(stringBuffer), self, self.commonStrings.GET)
            self.isOnline = True
            return abeLicenseInterface
        except OSError as e:
            self.logUtil.put(self.EXCEPTION_IN_CLIENT, self, self.commonStrings.GET, e)
            self.logUtil.putF(self.TRYING_OTHER_SERVERS + ExceptionUtil.getInstance().getStackTrace(e), self, self.commonStrings.GET)
            if not (unicode(e).startsWith(self.HOST_NOT_RESOLVED)):
                return self.tryAnother(anyType)
            else:
                self.isOnline = False
                raise Exception(self.HOST_NOT_RESOLVED_MSG)
        except XmlRpcException as e:
            self.logUtil.put(self.SERVER_REPORTED_ERROR, self, self.commonStrings.GET, e)
            return self.tryAnother(anyType)
        except Exception as e:
            self.logUtil.put(self.UNKNOWN_ERROR, self, self.commonStrings.GET, e)
            return self.tryAnother(anyType)
# from org.allbinary.logic.string.StringUtil import StringUtil
# from java.io.IOException import IOException
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.init.crypt.jcehelper.CryptInterface import CryptInterface
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.java.exception.ExceptionUtil import ExceptionUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.logic.system.security.licensing.AbeClientLicense import AbeClientLicense
# from org.allbinary.logic.system.security.licensing.AbeLicenseInterface import AbeLicenseInterface
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.util.ABHashtable import ABHashtable
# from org.apache.xmlrpc.XmlRpcClient import XmlRpcClient
# from org.apache.xmlrpc.XmlRpcException import XmlRpcException


