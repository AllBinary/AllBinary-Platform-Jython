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
# package org.allbinary.business.user.role

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class AdminRoleFactory(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.adminRoles = BasicArrayListD()
        self.storeAdminRoles = BasicArrayListD()
        self.storeManagementRoles = BasicArrayListD()
        self.productManagementRoles = BasicArrayListD()
        self.reviewManagementRoles = BasicArrayListD()
        self.customerManagementRoles = BasicArrayListD()
        self.workflowManagementRoles = BasicArrayListD()
        self.orderManagementRoles = BasicArrayListD()
        self.adjusterManagementRoles = BasicArrayListD()
        self.shippingManagementRoles = BasicArrayListD()
        self.webManagementRoles = BasicArrayListD()
    

    @staticmethod
    def getInstance():
        return AdminRoleFactory.instance
    

    def __init__(self):
        from ab.org.allbinary.business.user.role.BasicUserRoleFactory import BasicUserRoleFactory
        AdminRoleFactory._init_fields(self)
        basicUserRoleFactory = BasicUserRoleFactory.getInstance()
        self.adminRoles.add(basicUserRoleFactory.ADMINISTRATOR)
        self.storeAdminRoles.add(basicUserRoleFactory.ADMINISTRATOR)
        self.storeAdminRoles.add(basicUserRoleFactory.STOREMANAGER)
        self.storeManagementRoles.add(basicUserRoleFactory.ADMINISTRATOR)
        self.storeManagementRoles.add(basicUserRoleFactory.STOREMANAGER)
        self.storeManagementRoles.add(basicUserRoleFactory.CUSTOMERMANAGER)
        self.storeManagementRoles.add(basicUserRoleFactory.ADJUSTER)
        self.storeManagementRoles.add(basicUserRoleFactory.PRODUCTMANAGER)
        self.storeManagementRoles.add(basicUserRoleFactory.REVIEWER)
        self.storeManagementRoles.add(basicUserRoleFactory.SHIPPING)
        self.productManagementRoles.add(basicUserRoleFactory.ADMINISTRATOR)
        self.productManagementRoles.add(basicUserRoleFactory.STOREMANAGER)
        self.productManagementRoles.add(basicUserRoleFactory.PRODUCTMANAGER)
        self.reviewManagementRoles.add(basicUserRoleFactory.ADMINISTRATOR)
        self.reviewManagementRoles.add(basicUserRoleFactory.STOREMANAGER)
        self.reviewManagementRoles.add(basicUserRoleFactory.REVIEWER)
        self.customerManagementRoles.add(basicUserRoleFactory.ADMINISTRATOR)
        self.customerManagementRoles.add(basicUserRoleFactory.STOREMANAGER)
        self.customerManagementRoles.add(basicUserRoleFactory.CUSTOMERMANAGER)
        self.workflowManagementRoles.add(basicUserRoleFactory.ADMINISTRATOR)
        self.workflowManagementRoles.add(basicUserRoleFactory.STOREMANAGER)
        self.workflowManagementRoles.add(basicUserRoleFactory.WORKFLOWEDITOR)
        self.orderManagementRoles.add(basicUserRoleFactory.ADMINISTRATOR)
        self.orderManagementRoles.add(basicUserRoleFactory.STOREMANAGER)
        self.adjusterManagementRoles.add(basicUserRoleFactory.ADMINISTRATOR)
        self.adjusterManagementRoles.add(basicUserRoleFactory.STOREMANAGER)
        self.adjusterManagementRoles.add(basicUserRoleFactory.ADJUSTER)
        self.shippingManagementRoles.add(basicUserRoleFactory.ADMINISTRATOR)
        self.shippingManagementRoles.add(basicUserRoleFactory.STOREMANAGER)
        self.shippingManagementRoles.add(basicUserRoleFactory.SHIPPING)
        self.webManagementRoles.add(basicUserRoleFactory.ADMINISTRATOR)
        self.webManagementRoles.add(basicUserRoleFactory.STOREMANAGER)
        self.webManagementRoles.add(basicUserRoleFactory.WEBMANAGER)
        self.webManagementRoles.add(basicUserRoleFactory.WORKFLOWEDITOR)
        self.webManagementRoles.add(basicUserRoleFactory.VIEWEDITOR)
    

    def getProductManagementRoles(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.productManagementRoles
    

    def getAdminRoles(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.adminRoles
    

    def getStoreAdminRoles(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.storeAdminRoles
    

    def getStoreManagementRoles(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.storeManagementRoles
    

    def getReviewManagementRoles(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.reviewManagementRoles
    

    def getCustomerManagementRoles(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.customerManagementRoles
    

    def getWorkflowManagementRoles(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.workflowManagementRoles
    

    def getWebManagementRoles(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.webManagementRoles
    

    def getShippingManagementRoles(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.shippingManagementRoles
    

    def getAdjusterManagementRoles(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.adjusterManagementRoles
    

    def getOrderManagementRoles(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.orderManagementRoles
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


def _AdminRoleFactory_instance():
    return AdminRoleFactory()

lazy_static(AdminRoleFactory, "instance", _AdminRoleFactory_instance)

