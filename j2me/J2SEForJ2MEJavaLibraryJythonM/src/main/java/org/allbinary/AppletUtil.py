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
# package org.allbinary

from __future__ import absolute_import, division, print_function, unicode_literals



#import org.allbinary.logic.communication.log.PreLogUtil;
class AppletUtil(object):
    applet = False
    

    def __init__(self):
        pass
    

    @staticmethod
    def setApplet():
        AppletUtil.applet = True
    

    @staticmethod
    def isAppletLoader(anyType):
        return AppletUtil.applet


