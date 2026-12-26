# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2003 AllBinary 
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
# package org.allbinary.game.layer

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


# Java interface
class RTSInterface(object):
    

    def isSelfUpgradeable(self):
        raise NotImplementedError()
    

    def isCompleted(self):
        raise NotImplementedError()
    

    def getPercentComplete(self):
        raise NotImplementedError()
    

    def getLevel(self):
        raise NotImplementedError()
    

    def getMaxLevel(self):
        raise NotImplementedError()
    

    def getCost(self):
        raise NotImplementedError()
    

    def downgrade(self):
        raise NotImplementedError()
    

    def getDowngradeCost(self):
        raise NotImplementedError()
    

    def isDowngradeable(self):
        raise NotImplementedError()
    

    def getUpgradeCost(self):
        raise NotImplementedError()
    

    def isUpgradeable(self):
        raise NotImplementedError()
    

    def upgrade(self):
        raise NotImplementedError()


