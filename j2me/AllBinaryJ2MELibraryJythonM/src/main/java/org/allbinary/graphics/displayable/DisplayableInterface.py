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
# package org.allbinary.graphics.displayable

from __future__ import absolute_import, division, print_function, unicode_literals



# Java interface
class DisplayableInterface(object):
    

    def addCommand(self, cmd):
        from ab.javax.microedition.lcdui.Command import Command
        raise NotImplementedError()
    

    def getHeight(self):
        raise NotImplementedError()
    

    def getWidth(self):
        raise NotImplementedError()
    

    def removeCommand(self, cmd):
        from ab.javax.microedition.lcdui.Command import Command
        raise NotImplementedError()
    

    def setCommandListener(self, l):
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        raise NotImplementedError()
# from javax.microedition.lcdui.Command import Command
# from javax.microedition.lcdui.CommandListener import CommandListener


