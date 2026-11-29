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
# package org.allbinary.game.physics.acceleration

from __future__ import absolute_import, division, print_function, unicode_literals



class BasicAccelerationProperties(object):

    def _init_fields(self):
        if "forward" not in vars(self): self.forward = 0
        if "reverse" not in vars(self): self.reverse = 0
    

    def __init__(self, forward, reverse):
        BasicAccelerationProperties._init_fields(self)
        self.setForward(forward)
        self.setReverse(reverse)
    

    def setReverse(self, reverse):
        self.reverse = reverse
    

    def getReverse(self):
        return self.reverse
    

    def setForward(self, forward):
        self.forward = forward
    

    def getForward(self):
        return self.forward


