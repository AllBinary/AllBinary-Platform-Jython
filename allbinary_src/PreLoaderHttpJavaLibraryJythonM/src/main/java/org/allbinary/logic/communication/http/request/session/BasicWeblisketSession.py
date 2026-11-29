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
# package org.allbinary.logic.communication.http.request.session

from __future__ import absolute_import, division, print_function, unicode_literals



class BasicWeblisketSession(object):

    def _init_fields(self):
        if "session" not in vars(self): self.session = None
        if "pageContext" not in vars(self): self.pageContext = None
    

    def __init__(self, pageContext):
        BasicWeblisketSession._init_fields(self)
        self.pageContext = pageContext
        request = pageContext.getRequest()
        self.session = request.getSession(True)
    

    def setRole(self, aRole):
        from ab.org.allbinary.business.user.role.BasicUserRole import BasicUserRole
        from ab.org.allbinary.business.user.role.BasicUserRoleData import BasicUserRoleData
        self.session.setAttribute(unicode(BasicUserRoleData.NAME), aRole)
    

    def getRole(self):
        from ab.org.allbinary.business.user.role.BasicUserRole import BasicUserRole
        from ab.org.allbinary.business.user.role.BasicUserRoleData import BasicUserRoleData
        return self.session.getAttribute(unicode(BasicUserRoleData.NAME))
    

    def setPassword(self, password):
        from ab.org.allbinary.business.user.UserData import UserData
        self.session.setAttribute(UserData.PASSWORD, password)
    

    def setUserName(self, userName):
        from ab.org.allbinary.business.user.UserData import UserData
        self.session.setAttribute(UserData.USERNAME, userName)
    

    def setPaymentMethod(self, value):
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewayData import PaymentGatewayData
        self.session.setAttribute(unicode(PaymentGatewayData.NAME), value)
    

    def setAuthenticated_j0(self):
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSessionData import WeblisketSessionData
        from ab.org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
        self.session.setAttribute(WeblisketSessionData.AUTHENTICATED, BooleanFactory.getInstance().TRUE_STRING)
    

    def setAttempts(self, value):
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSessionData import WeblisketSessionData
        self.session.setAttribute(WeblisketSessionData.ATTEMPTS, value)
    

    def setTimeout(self, value):
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSessionData import WeblisketSessionData
        self.session.setAttribute(WeblisketSessionData.TIMEOUT, value)
    

    def setStoreName(self, value):
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        self.session.setAttribute(StoreFrontData.getInstance().NAME, value)
    

    def getWebAppPath(self):
        from ab.org.allbinary.globals.GLOBALS2 import GLOBALS2
        return self.session.getAttribute(GLOBALS2.WEBAPPPATH)
    

    def getUserName(self):
        from ab.org.allbinary.business.user.UserData import UserData
        return self.session.getAttribute(UserData.USERNAME)
    

    def getPassword(self):
        from ab.org.allbinary.business.user.UserData import UserData
        return self.session.getAttribute(UserData.PASSWORD)
    

    def getPaymentMethod(self):
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewayData import PaymentGatewayData
        return self.session.getAttribute(unicode(PaymentGatewayData.NAME))
    

    def getAuthentication(self):
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSessionData import WeblisketSessionData
        return self.session.getAttribute(WeblisketSessionData.AUTHENTICATED)
    

    def getAttempts(self):
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSessionData import WeblisketSessionData
        return self.session.getAttribute(WeblisketSessionData.ATTEMPTS)
    

    def getTimeout(self):
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSessionData import WeblisketSessionData
        return self.session.getAttribute(WeblisketSessionData.TIMEOUT)
    

    def getStoreName(self):
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        return self.session.getAttribute(StoreFrontData.getInstance().NAME)
    

    def setAuthenticated_j1(self, value):
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSessionData import WeblisketSessionData
        from ab.org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
        self.session.setAttribute(WeblisketSessionData.AUTHENTICATED, BooleanFactory.getInstance().FALSE_STRING)

    def setAuthenticated(self, *args):
        implementation = BasicWeblisketSession.__dict__.get("setAuthenticated_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, BasicWeblisketSession)(*args)
        return super(BasicWeblisketSession, self).setAuthenticated(*args)
    

    def clear(self):
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSessionData import WeblisketSessionData
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSessionData import WeblisketSessionData
        from ab.org.allbinary.business.user.UserData import UserData
        from ab.org.allbinary.business.user.role.BasicUserRoleData import BasicUserRoleData
        self.session.removeAttribute(WeblisketSessionData.AUTHENTICATED)
        self.session.removeAttribute(WeblisketSessionData.TIMEOUT)
        self.session.removeAttribute(unicode(BasicUserRoleData.NAME))
        self.session.removeAttribute(UserData.USERNAME)
    

    def getCreationTime(self):
        return self.session.getCreationTime()
    

    def getLastAccessedTime(self):
        lastAccessedTime = self.session.getLastAccessedTime()
        return lastAccessedTime
# from javax.servlet.http.HttpServletRequest import HttpServletRequest
# from javax.servlet.http.HttpSession import HttpSession
# from javax.servlet.jsp.PageContext import PageContext
# from org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
# from org.allbinary.business.user.UserData import UserData
# from org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewayData import PaymentGatewayData
# from org.allbinary.business.user.role.BasicUserRole import BasicUserRole
# from org.allbinary.business.user.role.BasicUserRoleData import BasicUserRoleData
# from org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
# from org.allbinary.globals.GLOBALS2 import GLOBALS2


