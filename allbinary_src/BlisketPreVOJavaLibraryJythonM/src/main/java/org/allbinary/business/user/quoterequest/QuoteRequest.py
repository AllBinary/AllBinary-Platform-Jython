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
# package org.allbinary.business.user.quoterequest

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import datetime
from ab.java.util.Calendar import Calendar


class QuoteRequest(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "id" not in vars(self): self.id = None
        if "userName" not in vars(self): self.userName = None
        if "projectInfo" not in vars(self): self.projectInfo = None
        if "userComments" not in vars(self): self.userComments = None
        if "budget" not in vars(self): self.budget = None
        if "timeFrame" not in vars(self): self.timeFrame = None
        if "comments" not in vars(self): self.comments = None

    def __init__(self, *args):
        if len(args) == 2:
            QuoteRequest._constructor2(self, *args)
        elif len(args) == 1:
            QuoteRequest._constructor1(self, *args)
    

    @java_hints(userName="str", request="HttpServletRequest")
    def _constructor2(self, userName, request):
        from ab.org.allbinary.business.quoterequest.QuoteRequestData import QuoteRequestData
        from ab.org.allbinary.data.generator.QuoteRequestIdGenerator import QuoteRequestIdGenerator
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        QuoteRequest._init_fields(self)
        quoteRequestData = QuoteRequestData.getInstance()
        self.id = QuoteRequestIdGenerator().getNext()
        self.setUserName(userName)
        self.setProjectInfo(request.getParameter(quoteRequestData.PROJECT_INFO))
        self.setUserComments(request.getParameter(quoteRequestData.CUSTOMER_COMMENTS))
        self.setBudget(request.getParameter(quoteRequestData.BUDGET))
        self.setTimeFrame(request.getParameter(quoteRequestData.TIMEFRAME))
        self.setComments(request.getParameter(quoteRequestData.COMMENTS))
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPER):
            self.logUtil.putF("Created with: " + java_str(self.toHashMap()), self, self.commonStrings.CONSTRUCTOR)
    

    @java_hints(hashMap="HashMap")
    def _constructor1(self, hashMap):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.quoterequest.QuoteRequestData import QuoteRequestData
        from ab.org.allbinary.business.user.UserData import UserData
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        QuoteRequest._init_fields(self)
        quoteRequestData = QuoteRequestData.getInstance()
        self.id = hashMap.get(quoteRequestData.ID)
        self.setUserName(hashMap.get(UserData.USERNAME))
        self.setProjectInfo(hashMap.get(quoteRequestData.PROJECT_INFO))
        self.setUserComments(hashMap.get(quoteRequestData.CUSTOMER_COMMENTS))
        self.setBudget(hashMap.get(quoteRequestData.BUDGET))
        self.setTimeFrame(hashMap.get(quoteRequestData.TIMEFRAME))
        self.setComments(hashMap.get(quoteRequestData.COMMENTS))
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPER):
            self.logUtil.putF("Created with: " + java_str(self.toHashMap()), self, self.commonStrings.CONSTRUCTOR)
    

    def isValid(self):
        from ab.org.allbinary.logic.communication.sql.AbSqlData import AbSqlData
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            valid = True
            if self.userName is None or len(self.userName) < 4 or len(self.userName) > 250:
                valid = False
            if self.projectInfo is None or len(self.projectInfo) < 0 or len(self.projectInfo) > AbSqlData.MAXBLOB:
                valid = False
            if self.userComments is None or len(self.userComments) < 0 or len(self.userComments) > AbSqlData.MAXBLOB:
                valid = False
            if self.budget is None or len(self.budget) < 0 or len(self.budget) > AbSqlData.MAXBLOB:
                valid = False
            if self.timeFrame is None or len(self.timeFrame) < 0 or len(self.timeFrame) > AbSqlData.MAXBLOB:
                valid = False
            if self.comments is None or len(self.comments) < 0 or len(self.comments) > AbSqlData.MAXBLOB:
                valid = False
            return valid
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put("Failed to validate form", self, self.commonStrings.IS_VALID, e)
            return False
    

    def validationInfo(self):
        from ab.org.allbinary.logic.communication.sql.AbSqlData import AbSqlData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            stringBuffer = StringMaker()
            if self.userName is None or len(self.userName) < 4 or len(self.userName) > 250:
                stringBuffer.append("Please enter a User Name with more than 4 characters.<br>")
            if self.projectInfo is None or len(self.projectInfo) < 0 or len(self.projectInfo) > AbSqlData.MAXBLOB:
                stringBuffer.append("Please enter Project Info with less than " + unicode(AbSqlData.MAXBLOB) + " characters.<br>")
            if self.userComments is None or len(self.userComments) < 0 or len(self.userComments) > AbSqlData.MAXBLOB:
                stringBuffer.append("Please enter User Comments with less than " + unicode(AbSqlData.MAXBLOB) + " characters.<br>")
            if self.budget is None or len(self.budget) < 0 or len(self.budget) > AbSqlData.MAXBLOB:
                stringBuffer.append("Please enter Budget with less than " + unicode(AbSqlData.MAXBLOB) + " characters.<br>")
            if self.timeFrame is None or len(self.timeFrame) < 0 or len(self.timeFrame) > AbSqlData.MAXBLOB:
                stringBuffer.append("Please enter time frame with less than " + unicode(AbSqlData.MAXBLOB) + " characters.<br>")
            if self.comments is None or len(self.comments) < 0 or len(self.comments) > AbSqlData.MAXBLOB:
                stringBuffer.append("Please enter comments with less than " + unicode(AbSqlData.MAXBLOB) + " characters.<br>")
            return unicode(stringBuffer)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put("Failed to generate validation error info", self, "validationInfo()", e)
            return "Error Validating Form"
    

    def toVector(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        values = BasicArrayListD()
        values.add(self.id)
        values.add(self.userName)
        values.add(self.projectInfo)
        values.add(self.userComments)
        values.add(self.budget)
        values.add(self.timeFrame)
        values.add(self.comments)
        calendar = Calendar.getInstance()
        time = java_new_string(unicode(int(calendar.getTimeInMillis())))
        values.add(time)
        values.add(time)
        return values
    

    def toHashMap(self):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.business.quoterequest.QuoteRequestData import QuoteRequestData
        from ab.org.allbinary.business.user.UserData import UserData
        from ab.org.allbinary.logic.StdUtil import StdUtil
        quoteRequestData = QuoteRequestData.getInstance()
        values = StdUtil.getInstance().createHashMap()
        values.put(UserData.USERNAME, self.userName)
        values.put(quoteRequestData.PROJECT_INFO, self.projectInfo)
        values.put(quoteRequestData.CUSTOMER_COMMENTS, self.userComments)
        values.put(quoteRequestData.BUDGET, self.budget)
        values.put(quoteRequestData.TIMEFRAME, self.timeFrame)
        values.put(quoteRequestData.COMMENTS, self.comments)
        calendar = Calendar.getInstance()
        time = java_new_string(unicode(int(calendar.getTimeInMillis())))
        values.put(EntryData.getInstance().LASTMODIFIED, time)
        return values
    

    @java_hints(value="str")
    def setUserName(self, value):
        self.userName = value
    

    @java_hints(value="str")
    def setProjectInfo(self, value):
        self.projectInfo = value
    

    @java_hints(value="str")
    def setUserComments(self, value):
        self.userComments = value
    

    @java_hints(value="str")
    def setBudget(self, value):
        self.budget = value
    

    @java_hints(value="str")
    def setTimeFrame(self, value):
        self.timeFrame = value
    

    @java_hints(value="str")
    def setComments(self, value):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.comments = value
        stringUtil = StringUtil.getInstance()
        if self.comments is None:
            self.comments = stringUtil.EMPTY_STRING
    

    def getUserName(self):
        return self.userName
    

    def getProjectInfo(self):
        return self.projectInfo
    

    def getUserComments(self):
        return self.userComments
    

    def getBudget(self):
        return self.budget
    

    def getTimeFrame(self):
        return self.timeFrame
    

    def getComments(self):
        return self.comments
# from java.util.Calendar import Calendar
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from javax.servlet.http.HttpServletRequest import HttpServletRequest
# from org.allbinary.business.entry.EntryData import EntryData
# from org.allbinary.business.quoterequest.QuoteRequestData import QuoteRequestData
# from org.allbinary.business.user.UserData import UserData
# from org.allbinary.data.generator.QuoteRequestIdGenerator import QuoteRequestIdGenerator
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.sql.AbSqlData import AbSqlData
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


