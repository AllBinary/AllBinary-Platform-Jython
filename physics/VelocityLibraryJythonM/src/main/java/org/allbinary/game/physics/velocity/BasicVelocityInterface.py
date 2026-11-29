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



# Java interface
class BasicVelocityInterface(object):
    

    def getVelocityXBasicDecimalP(self):
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        raise NotImplementedError()
    

    def getVelocityYBasicDecimalP(self):
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        raise NotImplementedError()
    

    def zero(self):
        raise NotImplementedError()
    

    def setVelocityWithBigDecimalAndDirection(self, magnitudeBasicDecimal, direction, otherDirection):
        from ab.org.allbinary.direction.Direction import Direction
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        raise NotImplementedError()
    

    def addVelocityWithBigDecimalAndDirection(self, magnitudeBasicDecimal, direction, otherDirection):
        from ab.org.allbinary.direction.Direction import Direction
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        raise NotImplementedError()
    

    def setVelocityWithDirection(self, magnitude, direction, otherDirection):
        from ab.org.allbinary.direction.Direction import Direction
        raise NotImplementedError()
    

    def addVelocityWithDirection(self, magnitude, direction, otherDirection):
        from ab.org.allbinary.direction.Direction import Direction
        raise NotImplementedError()
    

    def setVelocityWithBigDecimal(self, magnitudeBasicDecimal, angle, otherAngle):
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        from ab.org.allbinary.math.Angle import Angle
        raise NotImplementedError()
    

    def addVelocityWithBigDecimal(self, magnitudeBasicDecimal, angle, otherAngle):
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        from ab.org.allbinary.math.Angle import Angle
        raise NotImplementedError()
    

    def setVelocity(self, magnitude, angle, otherAngle):
        from ab.org.allbinary.math.Angle import Angle
        raise NotImplementedError()
    

    def addVelocity(self, magnitude, angle, otherAngle):
        from ab.org.allbinary.math.Angle import Angle
        raise NotImplementedError()
    

    def addVelocityi(self, magnitude, angle, otherAngle):
        raise NotImplementedError()
# from org.allbinary.direction.Direction import Direction
# from org.allbinary.logic.math.BasicDecimal import BasicDecimal
# from org.allbinary.math.Angle import Angle


