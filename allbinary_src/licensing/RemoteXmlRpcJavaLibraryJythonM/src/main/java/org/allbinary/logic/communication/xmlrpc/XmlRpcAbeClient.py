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
# package org.allbinary.logic.communication.xmlrpc

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_predicate


class XmlRpcAbeClient(object):
    isOnline = True

    def _init_fields(self):
        from ab.org.allbinary.game.rand.MyRandomFactory import MyRandomFactory
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.apache.xmlrpc.NullXmlRpcHandler import NullXmlRpcHandler
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "remoteMethod" not in vars(self): self.remoteMethod = None
        if "clientInfo" not in vars(self): self.clientInfo = None
        self.client = NullXmlRpcHandler.NULL_XML_RPC_HANDLER
        if "server" not in vars(self): self.server = 0
        if "start" not in vars(self): self.start = 0
        if "maxServers" not in vars(self): self.maxServers = 0
        if "isDone" not in vars(self): self.isDone = False
        self.START_SERVER = "Start With Server #"
        self.TRYING = "Trying Server #"
        self.SEP = CommonLabels.getInstance().COLON_SEP
        self.CLIENT_INFO = "Client Info: \n"
        self.RESULT = CommonLabels.getInstance().RESULT_ + CommonSeps.getInstance().NEW_LINE
        self.INVALID = "License data is Invalid Trying Other Servers"
        self.EXCEPTION_IN_CLIENT = "Exception in client"
        self.SERVER_REPORTED_ERROR = "Server reported error"
        self.UNKNOWN_ERROR = "Unknown License Retrieval Failure"
        self.TRYING_OTHER_SERVERS = "IOException Trying Other Servers"
        self.HOST_NOT_RESOLVED_MSG = "Not Trying Again Since Host Unresolved"
        self.HOST_NOT_RESOLVED = "Host is unresolved"
        self.myRandomFactory = MyRandomFactory.getInstance()
    

    def __init__(self, clientInfo, remoteMethod):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        XmlRpcAbeClient._init_fields(self)
        self.remoteMethod = remoteMethod
        self.clientInfo = clientInfo
        if clientInfo.getNumberOfLicenseServers() > 1:
            self.maxServers = clientInfo.getNumberOfLicenseServers() - 2
            self.start = self.myRandomFactory.getAbsoluteNextInt(self.maxServers) + 1
        elif clientInfo.getNumberOfLicenseServers() == 1:
            self.maxServers = 0
            self.start = 0
        self.isDone = False
        self.server = self.start
        stringBuffer = StringMaker()
        stringBuffer.append(self.START_SERVER)
        stringBuffer.appendint(self.getServer())
        stringBuffer.append(self.SEP)
        stringBuffer.append(clientInfo.getLicenseServer(self.getServer()))
        self.logUtil.putF(unicode(stringBuffer), self, self.commonStrings.CONSTRUCTOR)
    

    # throws Exception
    def get(self, anyType):
        from ab.org.allbinary.logic.NullUtil import NullUtil
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        ForcedLogUtil.log(self.commonStrings.NOT_IMPLEMENTED, self)
        return NullUtil.getInstance().NULL_OBJECT
    

    # throws Exception
    def tryAnother(self, anyType):
        if self.getServer() < self.getMaxServers():
            self.setServer(self.getServer() + 1)
        else:
            self.setServer(0)
        if self.getServer() != self.getStart() and not (self.isIsDone()):
            return self.get(anyType)
        else:
            self.setIsDone(True)
        raise Exception("Tried All Servers But Still Failed")
    

    def getClientInfo(self):
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        return self.clientInfo
    

    def getClient(self):
        from ab.org.apache.xmlrpc.XmlRpcHandler import XmlRpcHandler
        return self.client
    

    def setClient(self, client):
        from ab.org.apache.xmlrpc.XmlRpcClient import XmlRpcClient
        self.client = client
    

    def getServer(self):
        return self.server
    

    def setServer(self, server):
        self.server = server
    

    def getStart(self):
        return self.start
    

    def setStart(self, start):
        self.start = start
    

    def getMaxServers(self):
        return self.maxServers
    

    def setMaxServers(self, maxServers):
        self.maxServers = maxServers
    

    def isIsDone(self):
        return self.isDone
    

    def setIsDone(self, isDone):
        self.isDone = isDone
    

    def getRemoteMethod(self):
        return self.remoteMethod
# from org.allbinary.game.rand.MyRandomFactory import MyRandomFactory
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.apache.xmlrpc.NullXmlRpcHandler import NullXmlRpcHandler
# from org.apache.xmlrpc.XmlRpcClient import XmlRpcClient
# from org.apache.xmlrpc.XmlRpcHandler import XmlRpcHandler


