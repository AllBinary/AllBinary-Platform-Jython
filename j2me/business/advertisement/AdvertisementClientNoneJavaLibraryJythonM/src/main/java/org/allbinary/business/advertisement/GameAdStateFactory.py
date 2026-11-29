# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.business.advertisement

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.business.advertisement.GameAdStateFactoryInterface import GameAdStateFactoryInterface


class GameAdStateFactory(GameAdStateFactoryInterface):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.game.GameAdState import GameAdState
        self.gameAdStateArray = [GameAdState(AppNameLicensingAdConfiguration())]
        self.gameAdState = self.gameAdStateArray[0]

    def __init__(self):
        GameAdStateFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return GameAdStateFactory.instance
    

    def getCurrentInstance(self):
        from ab.org.allbinary.game.GameAdState import GameAdState
        return self.gameAdState
    

    # throws Exception
    def getInstanceForApp(self, softwareInformation):
        from ab.org.allbinary.logic.system.SoftwareInformation import SoftwareInformation
        self.gameAdState = self.gameAdStateArray[0]
        return self.gameAdStateArray[0]
    

    def isEnabled(self):
        return False
# from org.allbinary.game.GameAdState import GameAdState
# from org.allbinary.logic.system.SoftwareInformation import SoftwareInformation
from ab.org.allbinary.business.advertisement.AppNameLicensingAdConfiguration import AppNameLicensingAdConfiguration


def _GameAdStateFactory_instance():
    return GameAdStateFactory()

lazy_static(GameAdStateFactory, "instance", _GameAdStateFactory_instance)

