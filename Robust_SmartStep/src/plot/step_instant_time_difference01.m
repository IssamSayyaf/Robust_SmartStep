 
%%
clc;
clear;
clc;

% %%
% data_STL_test01 =  importdata('Prediction_smartstep_android_test1_STL01.csv',';',1);
% 
%%
data_RT_test01    =  importdata('Prediction_smartstep_android_test01_RT.csv',';',1);

% 
for i = 2:1:length(data_RT_test01.data(:,14))

    filter_step(i,1)      =  data_RT_test01.data(i,14) - data_RT_test01.data(i-1,14);  
    non_filter_step(i,1)  =  data_RT_test01.data(i,13) - data_RT_test01.data(i-1,13);  
end

count = 0;
%%
for j = 2:1:length(filter_step)  
    
       step_flag_Kotlin(j,1) = non_filter_step(j);
       step_temp = find(non_filter_step(1:j-1));

       if (non_filter_step(j) > 0)
           count = count + 1;
           
           if(count > 1)
               if(abs(max(step_temp) - j) < 30)       
                  step_flag_Kotlin(j,1) = 0;
               end       
           end
       end
end

%%
for j = 1:1:length(step_flag_Kotlin)
    if (step_flag_Kotlin(j,1) > 0)
        step_Kotlin(j,1) = data_RT_test01.data(j,2);
    end
end

%%
for j = 1:1:length(non_filter_step)
    if (non_filter_step(j,1) > 0)
        nonfilter_step_Kotlin(j,1) = data_RT_test01.data(j,2);
    end
end

%%
for j = 1:1:length(filter_step)
    if (filter_step(j,1) > 0)
        filter_step_Kotlin(j,1) = data_RT_test01.data(j,2);
    end
end



%%
figure(1)
subplot(2,1,1)
plot(data_RT_test01.data(:,1),'g')
hold on
plot(data_RT_test01.data(:,2),'r');
hold on
plot(nonfilter_step_Kotlin,'b*');

title('Test#01\_Step\_Detection\_GEOLOCIMU\_Kotlin\_Version2 (No-Decision)');
legend('Norme of accelration (Raw)','Norme of accelration (Butter Filter)','GEOLOCIMU\_Kotlin\_Version2\_Step\_Instant');
ylabel('Norme acceleration [m/s]');
xlabel('Samples')
xlim([0,length(data_RT_test01.data(:,14))])
ylim([5,30])
set(gca, 'fontsize',12)

subplot(2,1,2)
plot(data_RT_test01.data(:,1),'g')
hold on
plot(data_RT_test01.data(:,2),'r');
hold on
plot(filter_step_Kotlin,'b*');
% plot(step_Kotlin,'b*');

title('Test#01\_Step\_Detection\_GEOLOCIMU\_Kotlin\_Version2 (With-Decision (Real-time))');
legend('Norme of accelration (Raw)','Norme of accelration (Butter Filter)','GEOLOCIMU\_Kotlin\_Version2\_Step\_Instant');
ylabel('Norme acceleration [m/s]');
xlabel('Samples')
xlim([0,length(data_RT_test01.data(:,14))])
ylim([5,30])
set(gca, 'fontsize',12)

sum(non_filter_step)
sum(filter_step)
sum(step_flag_Kotlin)

