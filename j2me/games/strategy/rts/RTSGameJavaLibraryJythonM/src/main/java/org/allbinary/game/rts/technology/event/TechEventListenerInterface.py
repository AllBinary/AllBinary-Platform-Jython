# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2002 AllBinary 
#  
# By agreeing to this license you and any business entity you represent are 
# legally bound to the AllBinary Open License Version 1 legal agreement. 
#  
# You may obtain the AllBinary Open License Version 1 legal agreement from 
# AllBinary or the root directory of AllBinary's AllBinary Platform repository. 
#  
# Created By: Travis Berthelot  
# Generated Code Do Not Modify
# package org.allbinary.game.rts.technology.event

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface


# Java interface
@java_inherited_overloads
class TechEventListenerInterface(EventListenerInterface):
    

    def onTechEvent(self, event):
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        raise NotImplementedError()
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject


