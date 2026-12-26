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


class UserRoleFactory(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.business.user.modules.UserFactory import UserFactory
        from ab.org.allbinary.business.user.modules.admin.AdminUserFactory import AdminUserFactory
        from ab.org.allbinary.business.user.modules.admin.store.StoreAdminUserFactory import StoreAdminUserFactory
        from ab.org.allbinary.business.user.modules.admin.store.customer.CustomerStoreAdminUserFactory import CustomerStoreAdminUserFactory
        from ab.org.allbinary.business.user.modules.admin.store.order.OrderStoreAdminUserFactory import OrderStoreAdminUserFactory
        from ab.org.allbinary.business.user.modules.admin.store.order.adjust.AdjustOrderStoreAdminUserFactory import AdjustOrderStoreAdminUserFactory
        from ab.org.allbinary.business.user.modules.admin.store.order.review.ReviewOrderStoreAdminUserFactory import ReviewOrderStoreAdminUserFactory
        from ab.org.allbinary.business.user.modules.admin.store.order.ship.ShipOrderStoreAdminUserFactory import ShipOrderStoreAdminUserFactory
        from ab.org.allbinary.business.user.modules.admin.store.payment.PaymentStoreAdminUserFactory import PaymentStoreAdminUserFactory
        from ab.org.allbinary.business.user.modules.admin.store.product.ProductStoreAdminUserFactory import ProductStoreAdminUserFactory
        from ab.org.allbinary.business.user.modules.admin.store.web.WebStoreAdminUserFactory import WebStoreAdminUserFactory
        from ab.org.allbinary.business.user.modules.admin.store.web.view.editor.ViewEditorWebStoreAdminUserFactory import ViewEditorWebStoreAdminUserFactory
        from ab.org.allbinary.business.user.modules.admin.store.web.wizard.WizardWebStoreAdminUserFactory import WizardWebStoreAdminUserFactory
        from ab.org.allbinary.business.user.modules.admin.store.web.workflow.editor.WorkflowEditorWebStoreAdminUserFactory import WorkflowEditorWebStoreAdminUserFactory
        from ab.org.allbinary.business.user.modules.customer.subscriber.SubscriberUserFactory import SubscriberUserFactory
        from ab.org.allbinary.business.user.modules.customer.wholesale.WholesaleUserFactory import WholesaleUserFactory
        self.basicUserRoleFactory = BasicUserRoleFactory.getInstance()
        self.INSTALLER = UserRoleB(self.basicUserRoleFactory.INSTALLER, None)
        self.ADMINISTRATOR = UserRoleB(self.basicUserRoleFactory.ADMINISTRATOR, AdminUserFactory())
        self.CUSTOMER = UserRoleB(self.basicUserRoleFactory.CUSTOMER, UserFactory())
        self.SUBSCRIBERCUSTOMER = UserRoleB(self.basicUserRoleFactory.SUBSCRIBERCUSTOMER, SubscriberUserFactory())
        self.WHOLESALECUSTOMER = UserRoleB(self.basicUserRoleFactory.WHOLESALECUSTOMER, WholesaleUserFactory())
        self.STOREMANAGER = UserRoleB(self.basicUserRoleFactory.STOREMANAGER, StoreAdminUserFactory())
        self.PRODUCTMANAGER = UserRoleB(self.basicUserRoleFactory.PRODUCTMANAGER, ProductStoreAdminUserFactory())
        self.CUSTOMERMANAGER = UserRoleB(self.basicUserRoleFactory.CUSTOMERMANAGER, CustomerStoreAdminUserFactory())
        self.PAYMENTMANAGER = UserRoleB(self.basicUserRoleFactory.PAYMENTMANAGER, PaymentStoreAdminUserFactory())
        self.ORDERMANAGER = UserRoleB(self.basicUserRoleFactory.ORDERMANAGER, OrderStoreAdminUserFactory())
        self.WEBMANAGER = UserRoleB(self.basicUserRoleFactory.WEBMANAGER, WebStoreAdminUserFactory())
        self.REVIEWER = UserRoleB(self.basicUserRoleFactory.REVIEWER, ReviewOrderStoreAdminUserFactory())
        self.SHIPPING = UserRoleB(self.basicUserRoleFactory.SHIPPING, ShipOrderStoreAdminUserFactory())
        self.ADJUSTER = UserRoleB(self.basicUserRoleFactory.ADJUSTER, AdjustOrderStoreAdminUserFactory())
        self.WORKFLOWEDITOR = UserRoleB(self.basicUserRoleFactory.WORKFLOWEDITOR, WorkflowEditorWebStoreAdminUserFactory())
        self.WIZARD = UserRoleB(self.basicUserRoleFactory.WIZARD, WizardWebStoreAdminUserFactory())
        self.VIEWEDITOR = UserRoleB(self.basicUserRoleFactory.VIEWEDITOR, ViewEditorWebStoreAdminUserFactory())

    def __init__(self):
        UserRoleFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return UserRoleFactory.instance
# from org.allbinary.business.user.modules.UserFactory import UserFactory
# from org.allbinary.business.user.modules.admin.AdminUserFactory import AdminUserFactory
# from org.allbinary.business.user.modules.admin.store.StoreAdminUserFactory import StoreAdminUserFactory
# from org.allbinary.business.user.modules.admin.store.customer.CustomerStoreAdminUserFactory import CustomerStoreAdminUserFactory
# from org.allbinary.business.user.modules.admin.store.order.OrderStoreAdminUserFactory import OrderStoreAdminUserFactory
# from org.allbinary.business.user.modules.admin.store.order.adjust.AdjustOrderStoreAdminUserFactory import AdjustOrderStoreAdminUserFactory
# from org.allbinary.business.user.modules.admin.store.order.review.ReviewOrderStoreAdminUserFactory import ReviewOrderStoreAdminUserFactory
# from org.allbinary.business.user.modules.admin.store.order.ship.ShipOrderStoreAdminUserFactory import ShipOrderStoreAdminUserFactory
# from org.allbinary.business.user.modules.admin.store.payment.PaymentStoreAdminUserFactory import PaymentStoreAdminUserFactory
# from org.allbinary.business.user.modules.admin.store.product.ProductStoreAdminUserFactory import ProductStoreAdminUserFactory
# from org.allbinary.business.user.modules.admin.store.web.WebStoreAdminUserFactory import WebStoreAdminUserFactory
# from org.allbinary.business.user.modules.admin.store.web.view.editor.ViewEditorWebStoreAdminUserFactory import ViewEditorWebStoreAdminUserFactory
# from org.allbinary.business.user.modules.admin.store.web.wizard.WizardWebStoreAdminUserFactory import WizardWebStoreAdminUserFactory
# from org.allbinary.business.user.modules.admin.store.web.workflow.editor.WorkflowEditorWebStoreAdminUserFactory import WorkflowEditorWebStoreAdminUserFactory
# from org.allbinary.business.user.modules.customer.subscriber.SubscriberUserFactory import SubscriberUserFactory
# from org.allbinary.business.user.modules.customer.wholesale.WholesaleUserFactory import WholesaleUserFactory
from ab.org.allbinary.business.user.role.BasicUserRoleFactory import BasicUserRoleFactory
from ab.org.allbinary.business.user.role.UserRoleB import UserRoleB


def _UserRoleFactory_instance():
    return UserRoleFactory()

lazy_static(UserRoleFactory, "instance", _UserRoleFactory_instance)

