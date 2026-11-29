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
# package org.allbinary.game.layer

from __future__ import absolute_import, division, print_function, unicode_literals



class VehicleProperties(object):

    def _init_fields(self):
        if "velocityProperties" not in vars(self): self.velocityProperties = None
        if "vehicleFrictionProperties" not in vars(self): self.vehicleFrictionProperties = None
    

    def __init__(self, velocityProperties, vehicleFrictionProperties):
        from ab.org.allbinary.game.physics.velocity.VelocityProperties import VelocityProperties
        VehicleProperties._init_fields(self)
        self.velocityProperties = velocityProperties
        self.vehicleFrictionProperties = vehicleFrictionProperties
    

    def getVehicleFrictionProperties(self):
        return self.vehicleFrictionProperties
    

    def setVehicleFrictionProperties(self, vehicleFrictionProperties):
        self.vehicleFrictionProperties = vehicleFrictionProperties
    

    def getVelocityProperties(self):
        from ab.org.allbinary.game.physics.velocity.VelocityProperties import VelocityProperties
        return self.velocityProperties
# from org.allbinary.game.physics.velocity.VelocityProperties import VelocityProperties


