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
# package org.allbinary.game.physics

from __future__ import absolute_import, division, print_function, unicode_literals



class FrictionProperties(object):
    

    def __init__(self):
        pass
    

    def friction(self, velocityProperties, nominator):
        from ab.org.allbinary.game.physics.friction.FrictionData import FrictionData
        from ab.org.allbinary.game.physics.velocity.DragVelocityBehavior import DragVelocityBehavior
        from ab.org.allbinary.game.physics.velocity.VelocityProperties import VelocityProperties
        DragVelocityBehavior.instance.reduce(velocityProperties, nominator, FrictionData.getFrictionDenominator())
# from org.allbinary.game.physics.friction.FrictionData import FrictionData
# from org.allbinary.game.physics.velocity.DragVelocityBehavior import DragVelocityBehavior
# from org.allbinary.game.physics.velocity.VelocityProperties import VelocityProperties


