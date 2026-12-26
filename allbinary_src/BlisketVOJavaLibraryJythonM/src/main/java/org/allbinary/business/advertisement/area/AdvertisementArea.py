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
# package org.allbinary.business.advertisement.area

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.business.advertisement.area.AdvertisementAreaInterface import AdvertisementAreaInterface


class AdvertisementArea(AdvertisementAreaInterface):

    def _init_fields(self):
        if "name" not in vars(self): self.name = None
        if "storeName" not in vars(self): self.storeName = None
        if "description" not in vars(self): self.description = None
        if "advertisementAreaConstraintsInterface" not in vars(self): self.advertisementAreaConstraintsInterface = None
        if "campaign" not in vars(self): self.campaign = None
    

    @java_hints(hashMap="HashMap")
    def __init__(self, hashMap):
        from ab.org.allbinary.business.advertisement.area.AdvertisementAreaData import AdvertisementAreaData
        from ab.org.allbinary.business.advertisement.area.AdvertisementAreaData import AdvertisementAreaData
        from ab.org.allbinary.business.advertisement.area.AdvertisementAreaData import AdvertisementAreaData
        from ab.org.allbinary.business.advertisement.area.AdvertisementAreaConstraints import AdvertisementAreaConstraints
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.advertisement.campaign.AdvertisementCampaignData import AdvertisementCampaignData
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        from ab.org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
        from ab.org.w3c.dom.Document import Document
        AdvertisementArea._init_fields(self)
        self.name = hashMap.get(AdvertisementAreaData.getInstance().NAME)
        self.storeName = hashMap.get(StoreFrontData.getInstance().NAME)
        self.description = hashMap.get(AdvertisementAreaData.getInstance().DESCRIPTION)
        constraintsDomString = hashMap.get(AdvertisementAreaData.getInstance().CONSTRAINTS)
        document = getattr(DomDocumentHelper, "create_j1_2", DomDocumentHelper.create)(constraintsDomString)
        self.advertisementAreaConstraintsInterface = AdvertisementAreaConstraints(document)
        self.campaign = hashMap.get(AdvertisementCampaignData.getInstance().NAME)
    

    def getName(self):
        return self.name
    

    def getStoreName(self):
        return self.storeName
    

    def getDescription(self):
        return self.description
    

    def getConstraints(self):
        return self.advertisementAreaConstraintsInterface
    

    def getCampaign(self):
        return self.campaign
    

    @java_hints(name="str")
    def setName(self, name):
        self.name = name
    

    @java_hints(storeName="str")
    def setStoreName(self, storeName):
        self.storeName = storeName
    

    @java_hints(description="str")
    def setDescription(self, description):
        self.description = description
    

    @java_hints(advertisementConstraintsInterface="AdvertisementAreaConstraintsInterface")
    def setConstraints(self, advertisementConstraintsInterface):
        self.advertisementAreaConstraintsInterface = self.advertisementAreaConstraintsInterface
    

    @java_hints(campaign="str")
    def setCampaign(self, campaign):
        self.campaign = campaign
# from java.util.HashMap import HashMap
# from org.allbinary.business.advertisement.campaign.AdvertisementCampaignData import AdvertisementCampaignData
# from org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
# from org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
# from org.w3c.dom.Document import Document


