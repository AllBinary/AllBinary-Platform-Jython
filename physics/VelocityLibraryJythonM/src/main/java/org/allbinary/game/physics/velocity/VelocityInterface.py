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
# package org.allbinary.game.physics.velocity

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.game.physics.velocity.BasicVelocityInterface import BasicVelocityInterface


# Java interface
@java_inherited_overloads
class VelocityInterface(BasicVelocityInterface):
    

    def getMaxForwardVelocity(self):
        raise NotImplementedError()
    

    def getMaxReverseVelocity(self):
        raise NotImplementedError()
    

    def limitMaxXYForwardVelocity(self):
        raise NotImplementedError()
    

    def limitMaxXYReverseVelocity(self):
        raise NotImplementedError()
    

    def limitXYToForwardAndReverseMaxVelocity(self):
        raise NotImplementedError()
    

    def limitMaxXYVelocity(self, maxVelocity):
        raise NotImplementedError()
    

    def setMaxForwardVelocity(self, maxForwardVelocity):
        raise NotImplementedError()
    

    def setMaxReverseVelocity(self, maxReverseVelocity):
        raise NotImplementedError()


