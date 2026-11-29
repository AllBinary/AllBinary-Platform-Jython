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
# package org.allbinary.logic.communication.smtp.configuration.server

from __future__ import absolute_import, division, print_function, unicode_literals



# Java interface
class EmailServerConfigurationInterface(object):
    

    def setSmtpServer(self, value):
        raise NotImplementedError()
    

    def getSmtpServer(self):
        raise NotImplementedError()
    

    def getAccountName(self):
        raise NotImplementedError()
    

    def setAccountName(self, accountName):
        raise NotImplementedError()
    

    def getPassword(self):
        raise NotImplementedError()
    

    def setPassword(self, password):
        raise NotImplementedError()
    

    def log(self):
        raise NotImplementedError()
    

    def toString(self):
        raise NotImplementedError()

    def __str__(self):
        return self.toString()


