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



# Java interface
class WeblisketSessionInterface(object):
    

    def clear(self):
        raise NotImplementedError()
    

    def getAttempts(self):
        raise NotImplementedError()
    

    def getAuthentication(self):
        raise NotImplementedError()
    

    def getCreationTime(self):
        raise NotImplementedError()
    

    def getId(self):
        raise NotImplementedError()
    

    def getLastAccessedTime(self):
        raise NotImplementedError()
    

    # throws Exception
    def getOrder(self):
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderInterface import OrderInterface
        raise NotImplementedError()
    

    def getPassword(self):
        raise NotImplementedError()
    

    def getPaymentMethod(self):
        raise NotImplementedError()
    

    # throws Exception
    def getRole(self):
        from ab.org.allbinary.business.user.role.UserRole import UserRole
        raise NotImplementedError()
    

    def getStoreName(self):
        raise NotImplementedError()
    

    def getTimeout(self):
        raise NotImplementedError()
    

    def getUserName(self):
        raise NotImplementedError()
    

    def getWebAppPath(self):
        raise NotImplementedError()
    

    def removeBasket(self):
        raise NotImplementedError()
    

    def setAttempts(self, value):
        raise NotImplementedError()
    

    def setAuthenticated_j0(self):
        raise NotImplementedError()
    

    def setAuthenticated_j1(self, value):
        raise NotImplementedError()

    def setAuthenticated(self, *args):
        implementation = WeblisketSessionInterface.__dict__.get("setAuthenticated_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, WeblisketSessionInterface)(*args)
        return super(WeblisketSessionInterface, self).setAuthenticated(*args)
    

    def setPassword(self, password):
        raise NotImplementedError()
    

    def setPaymentMethod(self, value):
        raise NotImplementedError()
    

    def setRole(self, aRole):
        from ab.org.allbinary.business.user.role.UserRole import UserRole
        raise NotImplementedError()
    

    def setStoreName(self, value):
        raise NotImplementedError()
    

    def setTimeout(self, value):
        raise NotImplementedError()
    

    def setUserName(self, userName):
        raise NotImplementedError()
# from org.allbinary.business.user.commerce.inventory.order.OrderInterface import OrderInterface
# from org.allbinary.business.user.role.UserRole import UserRole


